"""Shared presentation for Campaign Intelligence. No campaign data is loaded here."""

from pathlib import Path

import streamlit as st

COLORS = ["#FAFAFA", "#ACACB6", "#797983", "#D4D4D8", "#90909A", "#55555F"]
# Discrete gray bands keep the matrix legible without a gradient.
SCALE = [
    (0, "#343438"),
    (0.15, "#343438"),
    (0.15, "#63636B"),
    (0.4, "#63636B"),
    (0.4, "#ACACB6"),
    (0.7, "#ACACB6"),
    (0.7, "#FAFAFA"),
    (1, "#FAFAFA"),
]


def styling():
    st.html(Path(__file__).with_name("obsidian.css"))


def identity():
    st.html("""
        <div class="identity">
            <div>Campaign<br>Intelligence</div>
        </div>
        <div class="descriptor">Multi-Brand Marketing Performance and Prediction</div>
    """)


def grid(frame, **options):
    """Use human-readable labels without changing the underlying dataframe."""
    labels = {}
    for name in frame.columns:
        if isinstance(name, str):
            title = name.replace("_", " ")
            if title.islower():
                title = title.capitalize()
            labels[name] = title.replace("roi", "ROI").replace("R2", "R²")
    st.dataframe(frame, column_config=labels, **options)


def metrics(values):
    with st.container(key="kpi"):
        for column, (label, value) in zip(st.columns(len(values)), values.items()):
            column.metric(label, value, border=True)


def plot(fig, title, height=285):
    """Keep categorical traces distinguishable without hue."""
    kind = fig.data[0].type
    fig.update_layout(
        template="none",
        font={"family": "Inter, sans-serif", "size": 12, "color": "#BDBDC5"},
        height=height,
        margin={"l": 6, "r": 12, "t": 12, "b": 6},
        colorway=COLORS,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hoverlabel={
            "bgcolor": "#151517",
            "bordercolor": "#55555F",
            "font_color": "#FAFAFA",
        },
        legend={
            "orientation": "h",
            "title": None,
            "x": 0,
            "y": -0.17,
            "font_color": "#E4E4E7",
        },
    )
    axes = {
        "gridcolor": "#343438",
        "zeroline": False,
        "automargin": True,
        "title_font_size": 12,
    }
    fig.update_xaxes(**axes, showgrid=False)
    fig.update_yaxes(**axes)
    if kind == "scatter" and len(fig.data) > 1:
        for trace, symbol in zip(fig.data, ["circle", "square", "diamond"]):
            trace.update(line_width=2, marker={"symbol": symbol, "size": 6})
        fig.update_layout(hovermode="x unified")
        fig.update_xaxes(nticks=6)
    elif kind == "scatter":
        fig.update_traces(marker={"color": COLORS[0], "size": 7})
    elif kind == "heatmap":
        fig.update_traces(texttemplate="%{z:,d}", xgap=2, ygap=2)
    elif kind == "pie":
        fig.update_traces(
            marker_line={"color": "#202023", "width": 2},
            textfont={"size": 11, "color": "#0A0A0B"},
            marker_colors=COLORS[:5] + ["#888891"],
            hole=0.62,
        )
        fig.add_annotation(
            x=0.5,
            y=0.5,
            xref="paper",
            yref="paper",
            text=f"<b>{sum(fig.data[0].values):,}</b><br>All campaigns",
            font={"size": 13, "color": "#FAFAFA"},
            showarrow=False,
        )
        fig.update_layout(
            legend={"x": 0.5, "xanchor": "center", "y": -0.04, "font_size": 11}
        )
    elif kind == "bar":
        fig.update_traces(marker_color="#D4D4D8")
    with st.container(border=True):
        st.markdown(f"**{title}**")
        st.plotly_chart(
            fig,
            width="stretch",
            theme=None,
            config={"displayModeBar": False},
            alt=title,
        )
