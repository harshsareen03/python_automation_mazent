#!/usr/bin/env python3
"""
invoice_generator.py
Generate a PDF invoice automatically from client & order details.

Example:
  python invoice_generator.py --client "John Doe" --items items.csv --output invoice.pdf
"""

import argparse
import csv
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


def generate_invoice(client_name, items_file, output_file):
    # Read items from CSV
    items = []
    with open(items_file, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)  # first row
        items.append(header + ["Total"])  # add "Total" column

        total_amount = 0
        for row in reader:
            desc, qty, price = row
            qty = int(qty)
            price = float(price)
            row_total = qty * price
            total_amount += row_total
            items.append([desc, qty, f"${price:.2f}", f"${row_total:.2f}"])

    # Add grand total row
    items.append(["", "", "Grand Total", f"${total_amount:.2f}"])

    # PDF setup
    doc = SimpleDocTemplate(output_file, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    elements.append(Paragraph(f"Invoice for {client_name}", styles["Title"]))
    elements.append(Spacer(1, 20))

    # Table
    table = Table(items, colWidths=[200, 80, 100, 100])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.gray),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BACKGROUND", (0, -1), (-1, -1), colors.lightgrey),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))
    elements.append(Paragraph("Thank you for your business!", styles["Normal"]))

    # Build PDF
    doc.build(elements)
    print(f"✅ Invoice generated: {output_file}")


def main():
    parser = argparse.ArgumentParser(description="Automated Invoice Generator")
    parser.add_argument("--client", required=True, help="Client name")
    parser.add_argument("--items", required=True, help="CSV file with items (desc, qty, price)")
    parser.add_argument("--output", default="invoice.pdf", help="Output PDF file")
    args = parser.parse_args()

    generate_invoice(args.client, args.items, args.output)


if __name__ == "__main__":
    main()
