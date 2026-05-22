# Sankey Chart — Household Cash Flow

A Python script that generates a Sankey diagram from a personal income statement, visualizing how total household income flows into savings and expense categories.

![Sankey Chart Example](sankey_chart.png)

## Overview

This tool takes a household cash flow statement and produces a clean, presentation-ready Sankey chart showing:

- **Total Inflows** splitting into **Savings** and **Available for Outflows**
- Expense categories with dollar amounts and percentages: Taxes, Living Expenses, Debt Repayments, Insurance Premiums, and Discretionary Cash Flow

The output is designed to drop directly onto a PowerPoint slide (transparent background, no title, readable labels with info boxes).

## Requirements

- Python 3.8+
- [Plotly](https://plotly.com/python/) — charting library
- [Kaleido](https://github.com/nicholasmccallum/kaleido) — static image export

```bash
pip install plotly kaleido
```

## Usage

```bash
python3 sankey_chart.py
```

This generates two output files:

| File | Description |
|------|-------------|
| `sankey_chart.html` | Interactive chart (open in browser, hover for details) |
| `sankey_chart.png` | High-res static image with transparent background (3840x3000 @ 2x) |

## Customization

Edit `sankey_chart.py` to adjust:

- **Data** — modify `node_labels`, `sources`, `targets`, and `values` to reflect your own income statement
- **Colors** — update `node_colors` and `link_color_map` dictionaries
- **Layout** — tweak `node_x` / `node_y` arrays to reposition nodes, or change `WIDTH` / `HEIGHT` for different aspect ratios
- **Labels** — adjust `font_size` and annotation styling in the annotations loop

## Source Data

The example uses the Clowney household income statement (`Cash Flow Statement.pdf`) with:

- **Total Inflows:** $145,500
- **Savings:** $14,140 (10%)
- **Available for Outflows:** $131,360 (90%)
  - Taxes: $40,147 (28%)
  - Living Expenses: $51,353 (35%)
  - Debt Repayments: $26,964 (19%)
  - Insurance Premiums: $5,028 (3%)
  - Discretionary Cash Flow: $7,868 (5%)

## License

MIT
