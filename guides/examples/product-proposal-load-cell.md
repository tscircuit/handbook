# Worked example: USB-C load cell controller cost breakdown

This example applies [section 5 of the product proposal worksheet](../product-proposal.md#5-cost-breakdown) to the actual **CH552E + HX711 USB-C Load Cell Controller**. It compares two ways of presenting the **same product and costs**. The before chart recreates the ambiguous interpretation; it is not a captured AI run or a hardware revision comparison.

**Scope:** One packaged CH552E + HX711 controller board; load cell, USB cable, sensor cable and enclosure are not included. The board is an unmanufactured prototype, not a validated or manufactured product.

**Pricing status:** Cached supplier reference prices; quantity tiers are unknown. These are illustrative inputs, not a confirmed quote for 100 boards. All manufacturing, packaging, freight and duty figures below are explicit assumptions. A real proposal must replace these inputs with an itemized quote for its production quantity. Supplier stock and assembly eligibility are unconfirmed.

## Before: the entire board is one slice

![Before: the assembled board subtotal hides its component prices and manufacturing costs](load-cell-cost-before.png)

| Cost line | Cost per packaged unit | Share |
| --- | ---: | ---: |
| Assembled board | $3.2450 | 86.65% |
| Packaging | $0.1500 | 4.01% |
| Inbound freight | $0.2500 | 6.68% |
| Duties | $0.1000 | 2.67% |
| **Total packaged unit COGS** | **$3.7450** | **100%** |

The **$3.2450 assembled-board slice** hides $1.9450 of components and $1.3000 of manufacturing. Reviewers cannot see which chip, connector or manufacturing charge drives the cost.

## After: every distinct part and manufacturing charge is visible

![After: 15 separate BOM part slices, four manufacturing slices, packaging, inbound freight and duties](load-cell-cost-after.png)

PCB components use related blue shades; manufacturing charges use orange shades. Packaging, inbound freight and duties have distinct colors that stay consistent between the two charts. Each component and charge keeps its own slice and labeled legend entry.

Repeated copies of the same part share one slice. For example, eight 100 nF capacitors at $0.0141 each contribute **$0.1128 per board**. The 100-board run needs 800 of these capacitors; their actual quantity-tier price still needs confirmation.

| Component / cost line | References | Part number / supplier code | Quantity per unit | Price per component | Cost per packaged unit | Share | Source / assumption |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| USB-C socket (J1) | J1 | TYPE-C-31-M-12 / [C165948](https://jlcpcb.com/partdetail/C165948) | 1 | $0.1872 | $0.1872 | 5.00% | Cached reference; 100-board tier unconfirmed |
| USB ESD protector (U3) | U3 | USBLC6-2SC6 / [C7519](https://jlcpcb.com/partdetail/C7519) | 1 | $0.1781 | $0.1781 | 4.76% | Cached reference; 100-board tier unconfirmed |
| CH552E MCU (U1) | U1 | CH552E / [C967938](https://jlcpcb.com/partdetail/C967938) | 1 | $0.5360 | $0.5360 | 14.31% | Cached reference; 100-board tier unconfirmed |
| HX711 ADC (U2) | U2 | HX711 / [C43656](https://jlcpcb.com/partdetail/C43656) | 1 | $0.6229 | $0.6229 | 16.63% | Cached reference; 100-board tier unconfirmed |
| SS8550 transistor (Q1) | Q1 | SS8550 Y2(RANGE:200-350) / [C8542](https://jlcpcb.com/partdetail/C8542) | 1 | $0.0157 | $0.0157 | 0.42% | Cached reference; 100-board tier unconfirmed |
| JST-SH socket (J2) | J2 | SM04B-SRSS-TB(LF)(SN) / [C160404](https://jlcpcb.com/partdetail/C160404) | 1 | $0.2151 | $0.2151 | 5.74% | Cached reference; 100-board tier unconfirmed |
| 5.1k resistors (R1, R2) | R1 R2 | 0603WAF5101T5E / [C23186](https://jlcpcb.com/partdetail/C23186) | 2 | $0.0015 | $0.0030 | 0.08% | Cached reference; 100-board tier unconfirmed |
| 20k resistor (R3) | R3 | 0603WAF2002T5E / [C4184](https://jlcpcb.com/partdetail/C4184) | 1 | $0.0022 | $0.0022 | 0.06% | Cached reference; 100-board tier unconfirmed |
| 8.2k resistor (R4) | R4 | 0603WAF8201T5E / [C25981](https://jlcpcb.com/partdetail/C25981) | 1 | $0.0035 | $0.0035 | 0.09% | Cached reference; 100-board tier unconfirmed |
| 4.7k resistor (R5) | R5 | 0603WAF4701T5E / [C23162](https://jlcpcb.com/partdetail/C23162) | 1 | $0.0028 | $0.0028 | 0.07% | Cached reference; 100-board tier unconfirmed |
| 10k resistors (R6, R7, R10) | R6 R7 R10 | 0603WAF1002T5E / [C25804](https://jlcpcb.com/partdetail/C25804) | 3 | $0.0052 | $0.0156 | 0.42% | Cached reference; 100-board tier unconfirmed |
| 100 ohm resistors (R8, R9) | R8 R9 | 0603WAF1000T5E / [C22775](https://jlcpcb.com/partdetail/C22775) | 2 | $0.0026 | $0.0052 | 0.14% | Cached reference; 100-board tier unconfirmed |
| 1uF capacitor (C1) | C1 | CL10A105KB8NNNC / [C15849](https://jlcpcb.com/partdetail/C15849) | 1 | $0.0152 | $0.0152 | 0.41% | Cached reference; 100-board tier unconfirmed |
| 100nF caps (C2-C6, C8-C10) | C2 C3 C4 C5 C6 C8 C9 C10 | CC0603KRX7R9BB104 / [C14663](https://jlcpcb.com/partdetail/C14663) | 8 | $0.0141 | $0.1128 | 3.01% | Cached reference; 100-board tier unconfirmed |
| 10uF capacitor (C7) | C7 | CL10A106KP8NNNC / [C19702](https://jlcpcb.com/partdetail/C19702) | 1 | $0.0297 | $0.0297 | 0.79% | Cached reference; 100-board tier unconfirmed |
| PCB fabrication | — | — | — | — | $0.3500 | 9.35% | Assumed $35.00 batch / 100 |
| PCB assembly (placement only) | — | — | — | — | $0.4500 | 12.02% | Assumed $45.00 batch / 100 |
| Setup / feeder fees | — | — | — | — | $0.3000 | 8.01% | Assumed $30.00 batch / 100 |
| Electrical testing | — | — | — | — | $0.2000 | 5.34% | Assumed $20.00 batch / 100 |
| Packaging | — | — | — | — | $0.1500 | 4.01% | Assumed per packaged unit |
| Inbound freight | — | — | — | — | $0.2500 | 6.68% | Assumed $25.00 batch / 100 |
| Duties | — | — | — | — | $0.1000 | 2.67% | Assumed $10.00 batch / 100 |
| **Total packaged unit COGS** | | | | | **$3.7450** | **100%** | |

Displayed percentages sum to 100.01% because each row is rounded to two decimal places. The chart uses unrounded costs, and the slices sum to exactly 100%.

The four assumed manufacturing batch charges total $130 / 100 = **$1.3000 per board**. With $1.9450 in components, the assembled board subtotal remains **$3.2450**. Packaging ($0.1500), inbound freight ($25 / 100 = $0.2500) and duties ($10 / 100 = $0.1000) bring the packaged unit total to **$3.7450** in both charts. The board subtotal is not added again to the after chart. Section 4 would use that same total; its 2× target selling price is **$7.49**. Outbound fulfillment, selling fees and one-time development costs belong in section 6.

**Largest cost and what would reduce it:** The HX711 is the largest individual slice at $0.6229 (16.63%). Confirm its quantity price and compare equivalent ADC sourcing before changing the design. Replacing the whole board is not a useful cost-reduction explanation.

## Sources and reproduction

- [Pinned product README](https://github.com/rushabhcodes/usb-c-load-cell/blob/828280dca59f8f5c70cc8d5c5c7c47d7d37002c8/README.md) and [actual PCB snapshot](https://github.com/rushabhcodes/usb-c-load-cell/blob/828280dca59f8f5c70cc8d5c5c7c47d7d37002c8/output/usb-c-load-cell.pcb.png).
- [Supplier BOM with cached prices, timestamps and limitations](https://github.com/rushabhcodes/usb-c-load-cell/blob/828280dca59f8f5c70cc8d5c5c7c47d7d37002c8/research/bom.csv). The local [source CSV](load-cell-bom-source.csv) preserves those observations. Some cached observations predate the example; no live pricing or stock check was performed here.
- [Exported assembly BOM](https://github.com/rushabhcodes/usb-c-load-cell/blob/828280dca59f8f5c70cc8d5c5c7c47d7d37002c8/output/bom.csv) confirms 26 populated components across all 15 distinct parts. Test points and mounting holes are not purchased BOM parts.
- [Explicit manufacturing and other cost assumptions](load-cell-example.json).
- [Download both charts and the full price table as a three-page PDF](product-proposal-load-cell.pdf).

Regenerate the two PNG charts, this Markdown and the PDF with Python plus `matplotlib`, `reportlab` and `pypdf` installed:

```sh
python guides/examples/generate-load-cell-example.py
```
