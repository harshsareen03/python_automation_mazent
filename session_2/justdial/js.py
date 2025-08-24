#!/usr/bin/env python3
"""
justdial_scraper.py
Search Justdial for a query in a given city and export listings to CSV.

Examples:
  python justdial_scraper.py --city "Delhi" --query "pizza" --pages 2 -o results.csv
  python justdial_scraper.py --city "Bengaluru" --query "hospitals" -o hospitals_blr.csv
"""

import csv
import re
import time
import sys
import argparse
from pathlib import Path
from urllib.parse import quote_plus
from urllib import robotparser

import requests
from bs4 import BeautifulSoup

BASE = "https://www.justdial.com"

HEADERS = {
    # Set a realistic UA; change occasionally if you run often
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-GB,en;q=0.9",
}

def can_fetch(url: str, ua: str = HEADERS["User-Agent"]) -> bool:
    """
    Check robots.txt to ensure the path is allowed.
    """
    try:
        rp = robotparser.RobotFileParser()
        rp.set_url(f"{BASE}/robots.txt")
        rp.read()
        return rp.can_fetch(ua, url)
    except Exception:
        # If robots check fails, default to not scraping.
        return False


def build_search_urls(city: str, query: str, pages: int):
    """
    Construct search URLs. Justdial usually uses paths like:
    https://www.justdial.com/{City}/{Query}
    Subsequent pages often follow .../page-2, page-3, etc.
    """
    city_path = quote_plus(city.strip())
    query_path = quote_plus(query.strip())
    urls = []

    # Page 1
    first = f"{BASE}/{city_path}/{query_path}"
    urls.append(first)

    # Page 2+ (common pattern is '/page-N')
    for p in range(2, pages + 1):
        urls.append(f"{first}/page-{p}")

    return urls


def extract_text(el):
    return re.sub(r"\s+", " ", el.get_text(strip=True)) if el else ""


def parse_listing(card) -> dict:
    """
    Parse a result card. Justdial's HTML can change; this aims to be resilient.
    We try common selectors and fallbacks.
    """
    # Title / Name
    title_el = (card.select_one("a[class*=resultbox_title]") or
                card.select_one("a[title]") or
                card.select_one("a"))
    title = extract_text(title_el)

    # Link (business page)
    link = ""
    if title_el and title_el.has_attr("href"):
        href = title_el["href"]
        link = href if href.startswith("http") else (BASE + href)

    # Rating and votes
    rating = ""
    votes = ""
    rating_el = (card.select_one("[class*=green-box]") or
                 card.select_one("[class*=rating]"))
    rating = extract_text(rating_el)

    votes_el = card.find(string=re.compile(r"\(?\d+\)?\s*Votes?", re.I))
    if votes_el:
        votes = re.sub(r"[^\d]", "", votes_el)

    # Address (try several selectors)
    addr_el = (card.select_one("[class*=address]") or
               card.select_one("span:contains('Address') ~ span") or
               card.select_one("p"))
    address = extract_text(addr_el)

    # Phone(s): try tel: links first
    phones = []
    for a in card.select('a[href^="tel:"]'):
        phone = a.get("href", "").replace("tel:", "").strip()
        if phone and phone not in phones:
            phones.append(phone)

    # Some pages obfuscate numbers with spans; attempt a crude fallback by
    # looking for digit-like text fragments in the card text (non-ideal, best-effort)
    if not phones:
        text = card.get_text(" ", strip=True)
        candidates = re.findall(r"(?:\+91[-\s]?)?\d{10}", text)
        for c in candidates:
            if c not in phones:
                phones.append(c)

    return {
        "title": title,
        "link": link,
        "rating": rating,
        "votes": votes,
        "address": address,
        "phones": ", ".join(phones),
    }


def scrape_page(url: str, session: requests.Session, delay: float):
    """
    Request and parse one results page.
    Returns list of listing dicts.
    """
    print(f"Fetching: {url}")
    resp = session.get(url, headers=HEADERS, timeout=20)
    if resp.status_code != 200:
        print(f"  ! HTTP {resp.status_code} — skipping this page")
        return []

    soup = BeautifulSoup(resp.text, "html.parser")

    # Try several container selectors to adapt to template changes
    cards = (soup.select("div.cntanr") or                 # older template
             soup.select("div.resultbox") or              # newer template
             soup.select("li.listing, div.listing"))      # generic fallbacks

    results = []
    for card in cards:
        try:
            item = parse_listing(card)
            if item["title"]:
                results.append(item)
        except Exception as e:
            # Keep going on minor parse errors
            print(f"  ! Parse error on a card: {e}")

    # Be polite: delay between requests
    time.sleep(delay)
    return results


def main():
    ap = argparse.ArgumentParser(description="Justdial search scraper (polite)")
    ap.add_argument("--city", required=True, help="City to search (e.g., Delhi, Bengaluru)")
    ap.add_argument("--query", required=True, help="Search term (e.g., pizza, hospitals)")
    ap.add_argument("--pages", type=int, default=1, help="Number of pages to fetch (default: 1)")
    ap.add_argument("-o", "--output", default="justdial_results.csv", help="Output CSV file")
    ap.add_argument("--delay", type=float, default=3.0, help="Delay between requests in seconds (default: 3.0)")
    args = ap.parse_args()

    urls = build_search_urls(args.city, args.query, max(1, args.pages))

    # robots.txt check (first URL enough to decide pattern)
    check_url = urls[0]
    if not can_fetch(check_url):
        print("Scraping disallowed by robots.txt or robots check failed. Aborting.", file=sys.stderr)
        sys.exit(2)

    session = requests.Session()
    session.headers.update(HEADERS)

    all_rows = []
    for url in urls:
        try:
            rows = scrape_page(url, session, args.delay)
            all_rows.extend(rows)
        except requests.RequestException as e:
            print(f"Network error: {e}. Continuing...")
        except Exception as e:
            print(f"Unexpected error: {e}. Continuing...")

    if not all_rows:
        print("No results found or unable to parse any listings.", file=sys.stderr)
        sys.exit(1)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)

    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["title", "link", "rating", "votes", "address", "phones"]
        )
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"✅ Saved {len(all_rows)} records to {out.resolve()}")


if __name__ == "__main__":
    main()
