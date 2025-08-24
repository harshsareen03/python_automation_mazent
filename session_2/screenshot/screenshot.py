#!/usr/bin/env python3
"""
screenshot_taker.py
Take screenshots manually or automatically at intervals.

Examples:
  python screenshot_taker.py --once
  python screenshot_taker.py --interval 10 --count 5
"""

import argparse
import time
from pathlib import Path
import pyautogui


def take_screenshot(output: Path, count: int = None):
    """
    Takes a screenshot and saves to output file.
    """
    screenshot = pyautogui.screenshot()
    screenshot.save(str(output))
    print(f"✅ Screenshot saved: {output}")


def auto_screenshots(folder: Path, interval: int, count: int):
    """
    Takes screenshots automatically at given intervals.
    """
    folder.mkdir(parents=True, exist_ok=True)

    for i in range(1, count + 1):
        filename = folder / f"screenshot_{i}.png"
        take_screenshot(filename)
        if i < count:
            time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description="Screenshot Taker Tool")
    parser.add_argument("--once", action="store_true", help="Take a single screenshot")
    parser.add_argument("--interval", type=int, help="Interval in seconds between screenshots")
    parser.add_argument("--count", type=int, help="Number of screenshots to take")
    parser.add_argument("--output", type=str, default="screenshots", help="Output file or folder")

    args = parser.parse_args()

    output = Path(args.output)

    if args.once:
        # Take a single screenshot
        if output.suffix.lower() not in [".png", ".jpg"]:
            output = output.with_suffix(".png")
        take_screenshot(output)
    elif args.interval and args.count:
        # Take multiple screenshots automatically
        auto_screenshots(output, args.interval, args.count)
    else:
        parser.error("Use --once OR both --interval and --count.")


if __name__ == "__main__":
    main()
