"""
Custom visual theme for the Netflix Content Intelligence project.

Most Netflix-EDA tutorials on YouTube/Kaggle reuse default matplotlib/seaborn
styling (default blue bars, default fonts, no consistent palette). This module
defines a single, reusable design system -- color palette, typography, and a
matching Plotly template -- so every chart in the notebook looks like it
belongs to the same product, not a stitched-together tutorial.
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import plotly.io as pio
import plotly.graph_objects as go

# ---------------------------------------------------------------------------
# Palette: Netflix-inspired but not literal (avoids the "red bars on white"
# cliché every tutorial uses). Dark charcoal background family with a red
# accent reserved ONLY for highlighting the single most important series.
# ---------------------------------------------------------------------------
BG = "#141414"          # near-black background (Netflix's own UI tone)
PANEL = "#1F1F1F"        # slightly lighter panel background
GRID = "#333333"
TEXT_PRIMARY = "#F5F5F1"
TEXT_MUTED = "#B3B3B3"

ACCENT_RED = "#E50914"        # reserved for the single highlighted series
ACCENT_GOLD = "#E6B800"
ACCENT_TEAL = "#2FBF9F"

# A muted, low-saturation qualitative palette for multi-series charts
# (genres, countries, directors) so nothing competes with the red accent.
QUALITATIVE = [
    "#5B8FB9",  # steel blue
    "#E6B800",  # gold
    "#2FBF9F",  # teal
    "#9A7FBF",  # muted purple
    "#E08E45",  # burnt orange
    "#6FBF73",  # sage green
    "#D97BA8",  # dusty rose
    "#8C8C8C",  # neutral grey (overflow / "other")
]

SEQUENTIAL = "rocket_r"   # seaborn/matplotlib colormap for heatmaps


def apply_matplotlib_theme():
    """Apply the dark, editorial theme to matplotlib/seaborn globally."""
    plt.rcParams.update({
        "figure.facecolor": BG,
        "axes.facecolor": PANEL,
        "savefig.facecolor": BG,
        "axes.edgecolor": GRID,
        "axes.labelcolor": TEXT_PRIMARY,
        "text.color": TEXT_PRIMARY,
        "xtick.color": TEXT_MUTED,
        "ytick.color": TEXT_MUTED,
        "grid.color": GRID,
        "grid.linewidth": 0.6,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
        "font.size": 11,
        "axes.titlesize": 15,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
        "figure.titlesize": 17,
        "figure.titleweight": "bold",
        "legend.frameon": False,
        "legend.labelcolor": TEXT_PRIMARY,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def style_ax(ax, title=None, subtitle=None, xlabel=None, ylabel=None):
    """Apply consistent title/label formatting to a single matplotlib Axes."""
    if title:
        ax.set_title(title, loc="left", pad=18, color=TEXT_PRIMARY)
    if subtitle:
        ax.text(0, 1.04, subtitle, transform=ax.transAxes,
                 fontsize=9.5, color=TEXT_MUTED, ha="left")
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=10, color=TEXT_MUTED)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=10, color=TEXT_MUTED)
    return ax


PLOTLY_TEMPLATE_NAME = "netflix_dark_editorial"


def register_plotly_theme():
    """Register a custom Plotly template matching the matplotlib theme."""
    template = go.layout.Template()
    template.layout = go.Layout(
        paper_bgcolor=BG,
        plot_bgcolor=PANEL,
        font=dict(family="Helvetica, Arial, sans-serif", color=TEXT_PRIMARY, size=13),
        title=dict(font=dict(size=20, color=TEXT_PRIMARY)),
        colorway=QUALITATIVE,
        xaxis=dict(gridcolor=GRID, zerolinecolor=GRID, linecolor=GRID),
        yaxis=dict(gridcolor=GRID, zerolinecolor=GRID, linecolor=GRID),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        margin=dict(t=70, l=60, r=30, b=50),
    )
    pio.templates[PLOTLY_TEMPLATE_NAME] = template
    pio.templates.default = PLOTLY_TEMPLATE_NAME
