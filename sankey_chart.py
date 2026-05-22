import plotly.graph_objects as go

total_inflow = 145500
total_savings = 14140
available_for_expenses = 131360

# Simple 3-column structure:
# Col 1: Total Inflows
# Col 2: Savings, Available for Outflows
# Col 3: Expense categories (from Available) + Savings (leaf)

node_labels = [
    # Column 1 (0)
    "Total Inflows  $145,500",                    # 0
    # Column 2 (1-2)
    "Savings  $14,140  (10%)",                    # 1
    "Available for Outflows  $131,360  (90%)",    # 2
    # Column 3 (3-7)
    "Taxes  $40,147  (28%)",                      # 3
    "Living Expenses  $51,353  (35%)",            # 4
    "Debt Repayments  $26,964  (19%)",            # 5
    "Insurance Premiums  $5,028  (3%)",           # 6
    "Discretionary Cash Flow  $7,868  (5%)",      # 7
]

node_x = [
    # Col 1
    0.01,
    # Col 2
    0.30, 0.30,
    # Col 3
    0.70, 0.70, 0.70, 0.70, 0.70,
]

node_y = [
    # Col 1
    0.38,
    # Col 2
    0.92, 0.28,
    # Col 3
    0.01, 0.22, 0.46, 0.68, 0.86,
]

node_text_anchor = [
    "left",
    "left", "left",
    "left", "left", "left", "left", "left",
]

sources = []
targets = []
values = []

def add_link(src, tgt, val):
    sources.append(src)
    targets.append(tgt)
    values.append(val)

# Col 1 → Col 2
add_link(0, 1, 14140)    # → Savings
add_link(0, 2, 131360)   # → Available for Outflows

# Col 2 → Col 3: Available → expense categories
add_link(2, 3, 40147)    # → Taxes
add_link(2, 4, 51353)    # → Living Expenses
add_link(2, 5, 26964)    # → Debt Repayments
add_link(2, 6, 5028)     # → Insurance Premiums
add_link(2, 7, 7868)     # → Discretionary Cash Flow

# --- Colors ---
node_colors = [
    "rgba(27, 94, 32, 0.9)",            # Total Inflows
    "rgba(46, 125, 50, 0.9)",           # Savings
    "rgba(55, 71, 79, 0.9)",            # Available for Outflows
    "rgba(211, 47, 47, 0.9)",           # Taxes
    "rgba(25, 118, 210, 0.9)",          # Living Expenses
    "rgba(156, 39, 176, 0.9)",          # Debt Repayments
    "rgba(255, 160, 0, 0.9)",           # Insurance Premiums
    "rgba(0, 150, 136, 0.9)",           # Discretionary Cash Flow
]

link_color_map = {
    1: "rgba(46, 125, 50, 0.18)",
    2: "rgba(55, 71, 79, 0.12)",
    3: "rgba(211, 47, 47, 0.18)",
    4: "rgba(25, 118, 210, 0.18)",
    5: "rgba(156, 39, 176, 0.18)",
    6: "rgba(255, 160, 0, 0.18)",
    7: "rgba(0, 150, 136, 0.18)",
}

link_colors = []
for s, t in zip(sources, targets):
    if s == 0:
        link_colors.append(link_color_map.get(t, "rgba(150,150,150,0.15)"))
    else:
        link_colors.append(link_color_map.get(t, "rgba(150,150,150,0.15)"))

# --- Build figure ---
fig = go.Figure(data=[go.Sankey(
    arrangement="fixed",
    node=dict(
        pad=45,
        thickness=26,
        line=dict(color="rgba(0,0,0,0)", width=0),
        label=[""] * len(node_labels),
        color=node_colors,
        x=node_x,
        y=node_y,
    ),
    link=dict(
        source=sources,
        target=targets,
        value=values,
        color=link_colors,
    ),
)])

# --- Annotations with background boxes ---
WIDTH = 1920
HEIGHT = 1500
ML, MR, MT, MB = 10, 10, 30, 30

plot_w = WIDTH - ML - MR
plot_h = HEIGHT - MT - MB

annotations = []
for i, (label, nx, ny, anchor) in enumerate(zip(node_labels, node_x, node_y, node_text_anchor)):
    paper_x = (ML + nx * plot_w) / WIDTH
    paper_y = 1.0 - (MT + ny * plot_h) / HEIGHT

    if anchor == "left":
        xanchor = "left"
        x_offset = 20
    else:
        xanchor = "right"
        x_offset = -20

    font_size = 17 if i <= 2 else 16

    annotations.append(dict(
        x=paper_x,
        y=paper_y,
        xref="paper",
        yref="paper",
        xanchor=xanchor,
        yanchor="middle",
        text=f"<b>{label}</b>",
        font=dict(
            family="Avenir Next, Avenir, Segoe UI, Arial",
            size=font_size,
            color="#1a1a1a",
        ),
        showarrow=False,
        bgcolor="rgba(255, 255, 255, 0.92)",
        bordercolor="rgba(200, 200, 200, 0.5)",
        borderwidth=1,
        borderpad=6,
        xshift=x_offset,
    ))

fig.update_layout(
    annotations=annotations,
    font=dict(size=15, family="Avenir Next, Avenir, Segoe UI, Arial", color="#333"),
    width=WIDTH,
    height=HEIGHT,
    margin=dict(l=ML, r=MR, t=MT, b=MB),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
)

# --- Export ---
output_dir = "/Users/austin/Desktop/CFP Project"

fig.write_html(f"{output_dir}/sankey_chart.html")
print("Saved: sankey_chart.html")

fig.write_image(f"{output_dir}/sankey_chart.png", scale=2, format="png")
print("Saved: sankey_chart.png")
