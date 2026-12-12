"""Generate the worked cost example with Python, matplotlib, reportlab and pypdf.

Run from any directory: python guides/examples/generate-load-cell-example.py
"""

import csv
import json
from decimal import Decimal
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / "load-cell-example.json").read_text())
QUANTITY = Decimal(CONFIG["production_quantity"])
SOURCE = (
    f"https://github.com/{CONFIG['source_repository']}/blob/"
    f"{CONFIG['source_revision']}/"
)
INK, MUTED = "#172b40", "#475c70"
SHORT_NAMES = {
    "C165948": "USB-C socket (J1)",
    "C7519": "USB ESD protector (U3)",
    "C967938": "CH552E MCU (U1)",
    "C43656": "HX711 ADC (U2)",
    "C8542": "SS8550 transistor (Q1)",
    "C160404": "JST-SH socket (J2)",
    "C23186": "5.1k resistors (R1, R2)",
    "C4184": "20k resistor (R3)",
    "C25981": "8.2k resistor (R4)",
    "C23162": "4.7k resistor (R5)",
    "C25804": "10k resistors (R6, R7, R10)",
    "C22775": "100 ohm resistors (R8, R9)",
    "C15849": "1uF capacitor (C1)",
    "C14663": "100nF caps (C2-C6, C8-C10)",
    "C19702": "10uF capacitor (C7)",
}


def money(amount):
    return f"${amount:.4f}"


def percent(amount, total):
    return f"{amount / total * 100:.2f}%"


def load_costs():
    with (ROOT / "load-cell-bom-source.csv").open(newline="") as f:
        bom = list(csv.DictReader(f))
    rows = []
    for item in bom:
        quantity = int(item["quantity_per_board"])
        assert quantity == len(item["references"].split())
        unit_price = Decimal(item["unit_price_usd"])
        rows.append({
            "name": SHORT_NAMES[item["jlc_code"]],
            "mpn": item["mpn"],
            "references": item["references"],
            "code": item["jlc_code"],
            "quantity": quantity,
            "unit_price": unit_price,
            "amount": quantity * unit_price,
            "status": "Cached reference",
            "basis": "Cached reference; 100-board tier unconfirmed",
            "category": "components",
        })
    for category in ["manufacturing_costs", "other_costs"]:
        for item in CONFIG[category]:
            if "batch_cost_usd" in item:
                batch = Decimal(item["batch_cost_usd"])
                amount = batch / QUANTITY
                basis = f"Assumed ${batch:.2f} batch / {int(QUANTITY)}"
            else:
                amount = Decimal(item["per_unit_cost_usd"])
                basis = "Assumed per packaged unit"
            rows.append({
                "name": item["name"], "amount": amount,
                "status": item["status"], "basis": basis,
                "category": category,
            })
    assert len(bom) == 15
    assert sum(int(item["quantity_per_board"]) for item in bom) == 26
    assert len({item["jlc_code"] for item in bom}) == 15
    assert len(rows) == 22
    return rows


def assign_colors(rows):
    for category, cmap_name in [("components", "Blues"), ("manufacturing_costs", "Oranges")]:
        members = [row for row in rows if row["category"] == category]
        cmap = plt.get_cmap(cmap_name)
        for index, row in enumerate(members):
            row["color"] = cmap(.4 + .5 * index / max(len(members) - 1, 1))
    other_colors = {"Packaging": "#2a9d8f", "Inbound freight": "#7c3aed", "Duties": "#64748b"}
    for row in rows:
        if row["category"] == "other_costs":
            row["color"] = other_colors[row["name"]]


def draw_chart(rows, total, state):
    fig = plt.figure(figsize=(14, 9), facecolor="white")
    fig.text(.045, .955, "tscircuit  /  Product proposal example", color=MUTED, size=12)
    title = "Before: one assembled-board slice" if state == "before" else "After: components and manufacturing itemized"
    fig.text(.045, .905, title, color=INK, size=23, weight="bold")
    fig.text(.045, .865, "USB-C Load Cell Controller  |  100-board scenario  |  USD per packaged board", color=MUTED, size=12)
    ax = fig.add_axes([.025, .225, .405, .63])
    wedges, _ = ax.pie(
        [float(row["amount"]) for row in rows],
        colors=[row["color"] for row in rows], startangle=90,
        counterclock=False, wedgeprops={"width": .28, "edgecolor": "white", "linewidth": .35},
    )
    assert len(wedges) == len(rows)
    ax.text(0, .08, money(total), ha="center", va="center", color=INK, size=27, weight="bold")
    ax.text(0, -.14, "per packaged board", ha="center", color=MUTED, size=12)
    ax.set_aspect("equal")
    fig.text(.465, .815, "Cost line", color=MUTED, size=11, weight="bold")
    fig.text(.87, .815, "USD / unit", color=MUTED, size=11, ha="right", weight="bold")
    fig.text(.965, .815, "Share", color=MUTED, size=11, ha="right", weight="bold")
    spacing = .027 if state == "after" else .075
    for index, row in enumerate(rows):
        y = .778 - index * spacing
        fig.patches.append(plt.Rectangle((.444, y - .002), .009, .013, transform=fig.transFigure, facecolor=row["color"], edgecolor="none"))
        fig.text(.465, y, row["name"], color=INK, size=10.6)
        fig.text(.87, y, money(row["amount"]), color=INK, ha="right", size=10.6)
        fig.text(.965, y, percent(row["amount"], total), color=INK, ha="right", size=10.6)
    caption = (
        "The $3.2450 board subtotal hides 15 distinct BOM parts and four manufacturing charges."
        if state == "before" else
        "All 15 BOM parts and four manufacturing charges remain separate, including tiny slices."
    )
    if state == "after":
        fig.text(.045, .165, "Blue shades: PCB components  |  Orange shades: manufacturing", color=MUTED, size=11)
    fig.text(.045, .12, caption, color=INK, size=12)
    fig.text(.045, .085, "Illustrative comparison: cached part prices + assumed manufacturing and other costs; not a supplier quote.", color=MUTED, size=10.3)
    fig.text(.045, .057, "Same product and total in both charts. Percentages are rounded; chart areas use unrounded costs.", color=MUTED, size=10.3)
    fig.savefig(ROOT / f"load-cell-cost-{state}.png", dpi=180)
    return fig


def table_pdf(rows, total):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=(1008, 648))
    c.setTitle("USB-C Load Cell Controller: itemized example costs")
    c.setFillColor(colors.HexColor(INK))
    c.setFont("Helvetica-Bold", 21)
    c.drawString(35, 610, "After: full component prices and manufacturing breakdown")
    c.setFont("Helvetica", 10)
    c.drawString(35, 590, "One packaged controller board; 100-board scenario; USD. All prices are illustrative inputs, not a confirmed quote.")
    c.drawString(35, 575, "No load cell, cables or enclosure. Manufacturing / setup / testing assumptions are separate from component prices.")
    style = ParagraphStyle("cell", fontName="Helvetica", fontSize=8, leading=9)
    def para(value):
        return Paragraph(str(value).replace("&", "&amp;"), style)
    data = [["Part / cost line", "MPN / supplier code", "Qty /\nboard", "USD /\ncomponent", "USD /\nunit", "Share", "Basis"]]
    for row in rows:
        data.append([
            para(row["name"]),
            para(f"{row['mpn']} / {row['code']}" if "mpn" in row else "-"),
            str(row.get("quantity", "-")),
            money(row["unit_price"]) if "unit_price" in row else "-",
            money(row["amount"]), percent(row["amount"], total), para(row["basis"]),
        ])
    data.append(["Total packaged unit COGS", "", "", "", money(total), "100%", "Same as before / section 4"])
    table = Table(data, colWidths=[204, 198, 43, 76, 73, 58, 286], repeatRows=1)
    table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor(INK)),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eaf1f8")),
        ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#eaf1f8")),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -2), [colors.white, colors.HexColor("#f6f8fa")]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (2, 1), (5, -1), "RIGHT"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, 0), .6, colors.HexColor("#bcc9d4")),
    ]))
    _, height = table.wrap(938, 520)
    assert height < 485, f"Table exceeds page: {height}"
    table.drawOn(c, 35, 555 - height)
    c.setFont("Helvetica", 8)
    c.drawString(35, 45, "Source: rushabhcodes/usb-c-load-cell @ " + CONFIG["source_revision"] + "; research/bom.csv.")
    c.drawString(35, 32, "Cached price tiers are unknown. Percentages rounded to 0.01%; displayed rows sum to 100.01% due to rounding. Exact slices sum to 100%.")
    c.showPage()
    c.save()
    return buffer


def write_markdown(rows, before, total):
    parts = sum(row["amount"] for row in rows if "mpn" in row)
    text = f"""# Worked example: USB-C load cell controller cost breakdown

This example applies [section 5 of the product proposal worksheet](../product-proposal.md#5-cost-breakdown) to the actual **CH552E + HX711 USB-C Load Cell Controller**. It compares two ways of presenting the **same product and costs**. The before chart recreates the ambiguous interpretation; it is not a captured AI run or a hardware revision comparison.

**Scope:** {CONFIG['scope']} The board is an unmanufactured prototype, not a validated or manufactured product.

**Pricing status:** {CONFIG['price_status']} All manufacturing, packaging, freight and duty figures below are explicit assumptions. A real proposal must replace these inputs with an itemized quote for its production quantity. Supplier stock and assembly eligibility are unconfirmed.

## Before: the entire board is one slice

![Before: the assembled board subtotal hides its component prices and manufacturing costs](load-cell-cost-before.png)

| Cost line | Cost per packaged unit | Share |
| --- | ---: | ---: |
"""
    for row in before:
        text += f"| {row['name']} | {money(row['amount'])} | {percent(row['amount'], total)} |\n"
    text += f"""| **Total packaged unit COGS** | **{money(total)}** | **100%** |

The **$3.2450 assembled-board slice** hides {money(parts)} of components and $1.3000 of manufacturing. Reviewers cannot see which chip, connector or manufacturing charge drives the cost.

## After: every distinct part and manufacturing charge is visible

![After: 15 separate BOM part slices, four manufacturing slices, packaging, inbound freight and duties](load-cell-cost-after.png)

PCB components use related blue shades; manufacturing charges use orange shades. Packaging, inbound freight and duties have distinct colors that stay consistent between the two charts. Each component and charge keeps its own slice and labeled legend entry.

Repeated copies of the same part share one slice. For example, eight 100 nF capacitors at $0.0141 each contribute **$0.1128 per board**. The 100-board run needs 800 of these capacitors; their actual quantity-tier price still needs confirmation.

| Component / cost line | References | Part number / supplier code | Quantity per unit | Price per component | Cost per packaged unit | Share | Source / assumption |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
"""
    for row in rows:
        part = f"{row['mpn']} / [{row['code']}](https://jlcpcb.com/partdetail/{row['code']})" if "mpn" in row else "—"
        price = money(row["unit_price"]) if "unit_price" in row else "—"
        text += f"| {row['name']} | {row.get('references', '—')} | {part} | {row.get('quantity', '—')} | {price} | {money(row['amount'])} | {percent(row['amount'], total)} | {row['basis']} |\n"
    text += f"""| **Total packaged unit COGS** | | | | | **{money(total)}** | **100%** | |

Displayed percentages sum to 100.01% because each row is rounded to two decimal places. The chart uses unrounded costs, and the slices sum to exactly 100%.

The four assumed manufacturing batch charges total $130 / 100 = **$1.3000 per board**. With {money(parts)} in components, the assembled board subtotal remains **$3.2450**. Packaging ($0.1500), inbound freight ($25 / 100 = $0.2500) and duties ($10 / 100 = $0.1000) bring the packaged unit total to **{money(total)}** in both charts. The board subtotal is not added again to the after chart. Section 4 would use that same total; its 2× target selling price is **${total * 2:.2f}**. Outbound fulfillment, selling fees and one-time development costs belong in section 6.

**Largest cost and what would reduce it:** The HX711 is the largest individual slice at $0.6229 ({percent(Decimal('0.6229'), total)}). Confirm its quantity price and compare equivalent ADC sourcing before changing the design. Replacing the whole board is not a useful cost-reduction explanation.

## Sources and reproduction

- [Pinned product README]({SOURCE}README.md) and [actual PCB snapshot]({SOURCE}output/usb-c-load-cell.pcb.png).
- [Supplier BOM with cached prices, timestamps and limitations]({SOURCE}{CONFIG['bom_source_path']}). The local [source CSV](load-cell-bom-source.csv) preserves those observations. Some cached observations predate the example; no live pricing or stock check was performed here.
- [Exported assembly BOM]({SOURCE}{CONFIG['exported_bom_path']}) confirms 26 populated components across all 15 distinct parts. Test points and mounting holes are not purchased BOM parts.
- [Explicit manufacturing and other cost assumptions](load-cell-example.json).
- [Download both charts and the full price table as a three-page PDF](product-proposal-load-cell.pdf).

Regenerate the two PNG charts, this Markdown and the PDF with Python plus `matplotlib`, `reportlab` and `pypdf` installed:

```sh
python guides/examples/generate-load-cell-example.py
```
"""
    (ROOT / "product-proposal-load-cell.md").write_text(text)


def main():
    rows = load_costs()
    assign_colors(rows)
    total = sum(row["amount"] for row in rows)
    board = sum(row["amount"] for row in rows[:-3])
    before = [{"name": "Assembled board", "amount": board, "color": "#1555a1"}] + rows[-3:]
    assert total == Decimal("3.7450")
    assert board == Decimal("3.2450")
    assert sum(row["amount"] for row in before) == total
    before_chart = draw_chart(before, total, "before")
    after_chart = draw_chart(rows, total, "after")
    writer = PdfWriter()
    for fig in [before_chart, after_chart]:
        buffer = BytesIO()
        fig.savefig(buffer, format="pdf", metadata={"CreationDate": None, "ModDate": None})
        writer.append(PdfReader(buffer))
        plt.close(fig)
    writer.append(PdfReader(table_pdf(rows, total)))
    writer.add_metadata({"/Title": "USB-C load cell controller: before and after cost breakdown"})
    with (ROOT / "product-proposal-load-cell.pdf").open("wb") as f:
        writer.write(f)
    write_markdown(rows, before, total)
    print(f"Generated before/after: 15 BOM parts, 26 components, 22 cost lines; total {money(total)}.")


if __name__ == "__main__":
    main()
