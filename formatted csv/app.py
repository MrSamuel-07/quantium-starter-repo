import pandas as pd
from dash import Dash, dcc, html
import plotly.express as px

# 1. Load the cleaned sales dataset
DATA_FILE = r'D:\Portfolio\Forage internship\starter repo\quantium-starter-repo\formatted csv\formatted_pink_morsels_sales.csv'

df = pd.read_csv(DATA_FILE)

# Parse date and sort chronologically
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(by="date")

# Aggregate total daily sales across all regions
daily_sales = df.groupby("date")["sales"].sum().reset_index()

# Define the date of the price increase
PRICE_INCREASE_DATE = "2021-01-15"

# Calculate daily average sales before and after the price increase
before_increase = daily_sales[daily_sales["date"] < PRICE_INCREASE_DATE]
after_increase = daily_sales[daily_sales["date"] >= PRICE_INCREASE_DATE]

avg_before = before_increase["sales"].mean()
avg_after = after_increase["sales"].mean()

# Determine the explicit answer to Soul Foods' question
if avg_after > avg_before:
    answer_title = "SALES WERE HIGHER AFTER THE PRICE INCREASE"
    answer_detail = f"Average Daily Revenue AFTER Jan 15, 2021: ${avg_after:,.2f}  |  BEFORE: ${avg_before:,.2f}"
else:
    answer_title = "SALES WERE HIGHER BEFORE THE PRICE INCREASE"
    answer_detail = f"Average Daily Revenue BEFORE Jan 15, 2021: ${avg_before:,.2f}  |  AFTER: ${avg_after:,.2f}"

# 2. Build the Plotly Line Chart
fig = px.line(
    daily_sales,
    x="date",
    y="sales",
    title="Pink Morsel Total Daily Sales Over Time",
    labels={"date": "Date", "sales": "Total Daily Sales ($)"},
    template="plotly_white"
)

# Customize chart styling
fig.update_traces(line_color="#2563eb", line_width=2)

# Add vertical reference line for the price increase date
fig.add_vline(
    x=PRICE_INCREASE_DATE,
    line_width=2.5,
    line_dash="dash",
    line_color="#dc2626",
    annotation_text=" Price Increase (Jan 15, 2021)",
    annotation_position="top left",
    annotation_font_color="#dc2626",
    annotation_font_size=13,
    annotation_font_weight="bold"
)

# Add horizontal average line markers for Before vs After visual distinction
fig.add_shape(
    type="line",
    x0=daily_sales["date"].min(),
    x1=PRICE_INCREASE_DATE,
    y0=avg_before,
    y1=avg_before,
    line=dict(color="#64748b", width=2, dash="dot"),
)

fig.add_shape(
    type="line",
    x0=PRICE_INCREASE_DATE,
    x1=daily_sales["date"].max(),
    y0=avg_after,
    y1=avg_after,
    line=dict(color="#16a34a", width=2, dash="dot"),
)

fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Total Daily Sales ($)",
    hovermode="x unified",
    margin=dict(l=40, r=40, t=60, b=40)
)

# 3. Initialize Dash App
app = Dash(__name__)
app.title = "Soul Foods - Pink Morsel Sales Analysis"

# 4. Define Layout
app.layout = html.Div(
    style={
        "fontFamily": "'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
        "backgroundColor": "#f8fafc",
        "minHeight": "100vh",
        "padding": "30px 20px"
    },
    children=[
        html.Div(
            style={
                "maxWidth": "1100px",
                "margin": "0 auto",
                "backgroundColor": "#ffffff",
                "padding": "32px",
                "borderRadius": "12px",
                "boxShadow": "0 4px 6px -1px rgba(0,0,0,0.1), 0 2px 4px -2px rgba(0,0,0,0.05)"
            },
            children=[
                # Title / Header
                html.Header(
                    style={"textAlign": "center", "marginBottom": "28px"},
                    children=[
                        html.H1(
                            "Soul Foods: Pink Morsel Visualizer",
                            style={"color": "#0f172a", "fontSize": "32px", "fontWeight": "700", "margin": "0 0 8px 0"}
                        ),
                        html.P(
                            "Performance analysis surrounding the Pink Morsel price increase on January 15th, 2021.",
                            style={"color": "#64748b", "fontSize": "16px", "margin": "0"}
                        )
                    ]
                ),

                # Executive Answer Banner
                html.Div(
                    style={
                        "backgroundColor": "#f0fdf4" if avg_after > avg_before else "#eff6ff",
                        "borderLeft": f"6px solid {'#16a34a' if avg_after > avg_before else '#2563eb'}",
                        "padding": "20px",
                        "borderRadius": "6px",
                        "marginBottom": "28px"
                    },
                    children=[
                        html.H3(
                            "Core Question Answered:",
                            style={"margin": "0 0 6px 0", "color": "#0f172a", "fontSize": "16px", "fontWeight": "600"}
                        ),
                        html.P(
                            "Were sales higher before or after the Pink Morsel price increase on January 15, 2021?",
                            style={"margin": "0 0 10px 0", "color": "#334155", "fontSize": "14px"}
                        ),
                        html.Div(
                            answer_title,
                            style={
                                "fontSize": "20px",
                                "fontWeight": "bold",
                                "color": "#15803d" if avg_after > avg_before else "#1d4ed8",
                                "margin": "0 0 4px 0"
                            }
                        ),
                        html.P(
                            answer_detail,
                            style={"fontSize": "14px", "color": "#475569", "margin": "0"}
                        )
                    ]
                ),

                # Line Chart Graph
                dcc.Graph(
                    id="sales-line-chart",
                    figure=fig
                )
            ]
        )
    ]
)

if __name__ == "__main__":
    app.run(debug=True)