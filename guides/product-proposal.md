# Product proposal worksheet

Use this worksheet to decide whether a product is worth building. Set the **target selling price at 2× the packaged unit cost for a 100-unit production run**. Show why a buyer would choose it at that price and whether the first 100 sales would break even.

Fill in the [PDF worksheet](product-proposal.pdf) or copy this Markdown template. In the PDF, use your editor’s **Add Image** tool to place pictures in the blank frames. In Markdown, paste or drag an image onto the line containing `&nbsp;`, or replace that line with `![description](image-url)`. If you attach an image separately, record its filename below the frame.

## 1. Product and demand

| Product name | Proposed by | Date |
| --- | --- | --- |
| [Name] | [Name or Slack handle] | [YYYY-MM-DD] |

**What are we selling?** [Describe one sellable unit, what comes with it and the job it does.]

**Who buys it, and what do they use today?** [Identify a specific buyer, the task and the problem with their current approach.]

**What tells us they want it?** [Give a concrete signal and its source. For example, link a customer request or quote a recurring complaint from reviews.]

**Where will we reach the first buyers?** [Name a sales channel or a community where these buyers already look.]

**Currency for all prices and costs** [e.g. USD]

### Amazon Seller Central sales (optional)

Record the units-sold figure or range exactly as shown. Include the marketplace and reporting period. [Product Opportunity Explorer](https://sell.amazon.com/tools/product-opportunity-explorer)

| Units sold (optional) | Niche or ASIN and marketplace | Reporting period | Source link or screenshot |
| --- | --- | --- | --- |
| [Count or range] | [Niche or product ID, country] | [Dates shown] | [Link or filename] |

## 2. Product render

Show the whole product as the buyer would receive it. Include anything sold with the unit. A concept sketch also works.

<table>
<tr><td width="900" height="520">

<!-- Insert the main product render here. -->
&nbsp;

</td></tr>
</table>

**Caption** [Point out the feature that matters to the buyer.]

**Image link or attachment name** [Link or filename]

## 3. Product detail or use in context (optional)

Use this second view to show scale, a connection, a control or the product in the buyer’s hands.

<table>
<tr><td width="900" height="520">

<!-- Insert a second render or sketch here. -->
&nbsp;

</td></tr>
</table>

**Caption** [What does this view help the buyer understand?]

**Image link or attachment name** [Link or filename]

## 4. Unit cost and target price

Estimate the cost of **one packaged, sellable unit** in a **100-unit production run**. Enter zero where a cost does not apply.

For a JLCPCB board estimate, replace `board.circuit.tsx` with your design file and run the following command in your project.

```sh
tsci quote estimate board.circuit.tsx --quantity 100 --assembled 100
```

Use the **grand total per assembled board** for the board line in this summary. Keep the itemized component prices and manufacturing charges for the breakdown in section 5. Check the estimate for unpriced parts. Add those and any costs outside the estimate. Count freight and duties once. [tsci quote options](https://github.com/tscircuit/cli/blob/main/cli/quote/shared.ts)

| Cost per unit | At 100 units |
| --- | ---: |
| Assembled board or core product | [Amount] |
| Enclosure, accessories and final assembly | [Amount] |
| Packaging | [Amount] |
| Other unit costs, such as additional inbound freight, duty and testing | [Amount] |
| **Total packaged unit COGS** | **[Sum]** |

**Cost sources and assumptions** [Link quotes or attach the estimate. Identify assumptions about unit costs, selling fees and one-time costs.]

| Target selling price | Proposed selling price per unit | Maximum unit COGS at proposed price |
| ---: | ---: | ---: |
| [2 × packaged unit COGS at 100 units] | [Amount the buyer pays] | [Proposed price ÷ 2] |

For example, a $48 board and $2 packaging give $50 unit COGS. The 2× target is **$100**, a 50% gross margin. A comparable $120 alternative costs the buyer $20 more.

## 5. Cost breakdown

Show where the packaged unit cost at 100 units goes, as a pie chart with **separate slices for each component and each manufacturing cost**. Use the same quote as section 4 and express every amount as a cost for **one packaged, sellable unit** at that production quantity.

- **Components:** Give each distinct BOM part its own slice, identified by its name or part number. Show its quantity per sellable unit, price per component at the 100-unit production quantity, and extended cost (quantity × component price) in the table below. Repeated copies of the same part can share one slice using their combined cost. For example, two connectors at $0.40 each contribute a $0.80 slice per sellable unit.
- **Manufacturing:** Show PCB fabrication, PCB assembly, setup fees, testing and any other applicable manufacturing charges as separate slices. Divide batch charges by 100 to get their cost per sellable unit. Keep enclosure, accessories, final assembly, packaging, inbound freight and duties separate too, where applicable.
- **Chart labels:** Label each slice or its legend entry with the cost line, amount per sellable unit and percentage of total packaged unit COGS. Use related shades for PCB components and a different color family for manufacturing, keeping every cost as a separate slice. Use a numbered legend if the labels are crowded; keep every component itemized in the table.
- **Check the total:** Do not use a single "assembled board," "components" or "manufacturing" slice. Replace the section 4 board subtotal with its component and manufacturing breakdown; do not add that subtotal again. Include unpriced parts as identified estimates and count each cost once. The slices and table must sum to the packaged unit COGS in section 4 and 100%.

See the [USB-C load cell controller before-and-after example](examples/product-proposal-load-cell.md) for charts and a full component price table, using cached reference prices and explicitly assumed manufacturing costs. A [PDF version](examples/product-proposal-load-cell.pdf) is also available.

<table>
<tr><td width="900" height="400">

<!-- Insert the pie chart with separate component and manufacturing cost slices here. -->
&nbsp;

</td></tr>
</table>

**Cost lines per unit at 100 units**

| Component or cost line | Quantity per sellable unit | Price per component | Cost per sellable unit | Share of total |
| --- | ---: | ---: | ---: | ---: |
| [Component name / part number] | [Quantity] | [Price at 100-unit production quantity] | [Quantity × price] | [%] |
| [Next component; add a row for each distinct BOM part] | [Quantity] | [Price] | [Quantity × price] | [%] |
| PCB fabrication | — | — | [Per-board cost] | [%] |
| PCB assembly | — | — | [Batch charge ÷ 100, if quoted per batch] | [%] |
| [Setup, testing or other manufacturing charge; one row each] | — | — | [Per-unit cost, or batch charge ÷ 100] | [%] |
| [Enclosure, accessories, final assembly, packaging, freight or duty; one row each] | — | — | [Per-unit cost] | [%] |
| **Total packaged unit COGS** | | | **[Sum, as in section 4]** | **100%** |

**Largest cost and what would reduce it** [Name the biggest slice and how it could shrink, e.g. a cheaper part, a larger run or another shipping method.]

**Quote source and chart attachment name** [Link the quote or checkout and name the chart image]

## 6. First 100 sales and decision

| Selling and fulfillment costs per sale | One-time launch costs | Result after 100 sales |
| ---: | ---: | ---: |
| [Marketplace/payment fees, outbound shipping and fulfillment] | [Development, prototypes and tooling, counted once] | [Signed amount] |

**Result after 100 sales** = 100 × (proposed selling price − packaged unit COGS at 100 units − selling and fulfillment costs per sale) − one-time launch costs. Zero is break-even.

At a $100 price and $50 unit COGS, $10 in fees and fulfillment leaves $40 per sale. The first 100 sales can cover $4,000 in one-time launch costs.

**Why would a buyer choose ours at the proposed price?** [Name the strongest alternative from sections 7 to 9. Compare its price and the feature that matters most. If ours costs more, give evidence that the buyer values the difference.]

**Recommendation** [Proceed / Revise / Pass]

**Reason or change needed** [Proceed only if the product can compete at the 2× price. Explain any first-100 loss and what would close the gap.]

### Submit to `#product-proposal` on Slack

Post one message with the completed **PDF or Markdown worksheet**, **at least one product render or sketch**, and **one image for each of the three alternatives**. Embed the images, attach them or link files reviewers can open. Include the alternative price sources and the cost estimate in the worksheet.

> I propose **[product]** for **[buyer]** at **[selling price]**. Our unit COGS at 100 units is **[amount]**, and our result after the first 100 sales is **[profit, break-even or loss in currency]**. The strongest alternative is **[name]** at **[price]**. Buyers would choose ours because **[specific reason]**. I recommend **[proceed / revise / pass]**. [Worksheet and images]
## 7. Alternative 1

Price the three closest ways the buyer could do the same job, including DIY. Use the same currency as section 1. The decision in section 6 compares against these. Compare equivalent configurations and include required accessories.

| Product or workaround and configuration | Comparable unit price | Listing URL or itemized cost source | Date checked |
| --- | ---: | --- | --- |
| [Name, model and contents] | [Amount] | [Link or attachment] | [Date] |

**Photo, listing screenshot or DIY sketch** — Show the configuration you priced.

<table>
<tr><td width="900" height="400">

<!-- Insert the image for alternative 1 here. -->
&nbsp;

</td></tr>
</table>

**Image source or attachment name** [Listing link, photo credit or filename]

**Trade-off against our product** [What price or feature difference would this buyer care about?]

## 8. Alternative 2

| Product or workaround and configuration | Comparable unit price | Listing URL or itemized cost source | Date checked |
| --- | ---: | --- | --- |
| [Name, model and contents] | [Amount] | [Link or attachment] | [Date] |

**Photo, listing screenshot or DIY sketch** — Show the configuration you priced.

<table>
<tr><td width="900" height="400">

<!-- Insert the image for alternative 2 here. -->
&nbsp;

</td></tr>
</table>

**Image source or attachment name** [Listing link, photo credit or filename]

**Trade-off against our product** [What price or feature difference would this buyer care about?]

## 9. Alternative 3

| Product or workaround and configuration | Comparable unit price | Listing URL or itemized cost source | Date checked |
| --- | ---: | --- | --- |
| [Name, model and contents] | [Amount] | [Link or attachment] | [Date] |

**Photo, listing screenshot or DIY sketch** — Show the configuration you priced.

<table>
<tr><td width="900" height="400">

<!-- Insert the image for alternative 3 here. -->
&nbsp;

</td></tr>
</table>

**Image source or attachment name** [Listing link, photo credit or filename]

**Trade-off against our product** [What price or feature difference would this buyer care about?]

