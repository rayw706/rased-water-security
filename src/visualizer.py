import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

BLUE = "#1B4F8A"
LIGHT_BLUE = "#4A9FD4"
GREEN = "#2ECC9B"
ORANGE = "#FF8C00"
RED = "#FF4444"
GRID = "#E0EEF9"
BG = "#FFFFFF"
TEXT = "#1B4F8A"

LAYOUT = dict(
    plot_bgcolor=BG,
    paper_bgcolor=BG,
    font=dict(color=TEXT, size=12),
    title_font=dict(size=15, color=BLUE),
    xaxis=dict(showgrid=True, gridcolor=GRID, color=TEXT, tickfont=dict(color=TEXT)),
    yaxis=dict(showgrid=True, gridcolor=GRID, color=TEXT, tickfont=dict(color=TEXT)),
    legend=dict(bgcolor=BG, bordercolor=GRID, font=dict(color=TEXT)),
)

def plot_yield_trend(df, region, crop="yield_wheat_tons"):
    region_data = df[df["region"] == region]
    crop_names = {
        "yield_wheat_tons": "Wheat",
        "yield_dates_tons": "Dates",
        "yield_vegetables_tons": "Vegetables"
    }
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=region_data["year"],
        y=region_data[crop],
        mode="lines+markers",
        line=dict(color=BLUE, width=3),
        marker=dict(size=8, color=LIGHT_BLUE),
        name=crop_names.get(crop, crop)
    ))
    fig.update_layout(
        title=f"{crop_names.get(crop, crop)} Yield Trend — {region}",
        xaxis_title="Year",
        yaxis_title="Yield (tons)",
        **LAYOUT
    )
    return fig

def plot_water_stress_map(df):
    latest = df[df["year"] == df["year"].max()].copy()
    latest["risk_label"] = latest["water_stress_index"].apply(
        lambda x: "Critical" if x >= 75 else "High" if x >= 50 else "Moderate" if x >= 25 else "Low"
    )
    color_map = {
        "Critical": RED,
        "High": ORANGE,
        "Moderate": "#FFD700",
        "Low": "#00CC44"
    }
    fig = px.scatter_mapbox(
        latest,
        lat="lat",
        lon="lon",
        color="risk_label",
        size="water_stress_index",
        hover_name="region",
        hover_data={"water_stress_index": True, "groundwater_level": True, "rainfall_mm": True},
        color_discrete_map=color_map,
        mapbox_style="open-street-map",
        zoom=4,
        center={"lat": 24.0, "lon": 44.0},
        title="Water Stress Index by Region — Saudi Arabia",
        size_max=40,
    )
    fig.update_layout(
        paper_bgcolor=BG,
        font=dict(color=TEXT, size=12),
        title_font=dict(size=15, color=BLUE),
        margin=dict(l=0, r=0, t=40, b=0),
        height=450,
        legend=dict(bgcolor=BG, font=dict(color=TEXT)),
    )
    return fig

def plot_groundwater_trend(df, region):
    region_data = df[df["region"] == region]
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=region_data["year"],
        y=region_data["groundwater_level"],
        marker_color=LIGHT_BLUE,
        name="Groundwater Level"
    ))
    fig.add_trace(go.Scatter(
        x=region_data["year"],
        y=region_data["water_stress_index"],
        mode="lines+markers",
        line=dict(color=RED, width=2),
        marker=dict(size=6, color=RED),
        name="Water Stress Index",
        yaxis="y2"
    ))
    fig.update_layout(
        title=f"Groundwater Level vs Water Stress — {region}",
        xaxis_title="Year",
        xaxis=dict(showgrid=True, gridcolor=GRID, color=TEXT, tickfont=dict(color=TEXT)),
        yaxis=dict(
            title="Groundwater Level (%)",
            showgrid=True,
            gridcolor=GRID,
            color=TEXT,
            tickfont=dict(color=TEXT),
            titlefont=dict(color=TEXT),
        ),
        yaxis2=dict(
            title="Water Stress Index",
            overlaying="y",
            side="right",
            color=TEXT,
            tickfont=dict(color=TEXT),
            titlefont=dict(color=TEXT),
        ),
        plot_bgcolor=BG,
        paper_bgcolor=BG,
        font=dict(color=TEXT, size=12),
        title_font=dict(size=15, color=BLUE),
        legend=dict(bgcolor=BG, bordercolor=GRID, font=dict(color=TEXT)),
    )
    return fig

def plot_crop_comparison(df, region):
    region_data = df[df["region"] == region]
    latest = region_data[region_data["year"] == region_data["year"].max()].iloc[0]
    crops = ["Wheat", "Dates", "Vegetables"]
    values = [latest["yield_wheat_tons"], latest["yield_dates_tons"], latest["yield_vegetables_tons"]]
    colors = [BLUE, LIGHT_BLUE, GREEN]
    fig = go.Figure(go.Bar(
        x=crops,
        y=values,
        marker_color=colors,
        text=[f"{v:.1f} tons" for v in values],
        textposition="outside",
        textfont=dict(color=TEXT),
    ))
    fig.update_layout(
        title=f"Crop Yield Comparison — {region} ({int(latest['year'])})",
        xaxis_title="Crop",
        yaxis_title="Yield (tons)",
        xaxis=dict(showgrid=False, color=TEXT, tickfont=dict(color=TEXT)),
        yaxis=dict(showgrid=True, gridcolor=GRID, color=TEXT, tickfont=dict(color=TEXT)),
        plot_bgcolor=BG,
        paper_bgcolor=BG,
        font=dict(color=TEXT, size=12),
        title_font=dict(size=15, color=BLUE),
        legend=dict(bgcolor=BG, font=dict(color=TEXT)),
    )
    return fig