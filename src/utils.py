"""
utils.py -- Shared Helper Functions
====================================
Reusable utility functions used by all analysis modules.
Handles chart saving, table saving, number formatting, and plot styling.
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns
from src.config import CHARTS_DIR, TABLES_DIR, SAVE_DPI, SAVE_FORMAT, COLOR_PALETTE


def setup_plot_style():
    """
    Apply a consistent visual style to all matplotlib/seaborn plots.
    Called once at the start of the program.
    """
    sns.set_theme(style="whitegrid", palette=COLOR_PALETTE)
    plt.rcParams.update({
        "figure.figsize": (12, 6),
        "axes.titlesize": 14,
        "axes.labelsize": 12,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        "figure.dpi": 100,         # Screen display DPI
        "savefig.dpi": SAVE_DPI,   # Saved file DPI (higher quality)
        "savefig.bbox": "tight",
    })


def save_chart(fig, filename):
    """
    Save a matplotlib figure to the output/charts/ folder.

    Parameters:
        fig      : matplotlib Figure object
        filename : Name for the file (without extension, e.g. 'passenger_domestic_yearly')
    """
    filepath = os.path.join(CHARTS_DIR, f"{filename}.{SAVE_FORMAT}")
    fig.savefig(filepath, dpi=SAVE_DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)  # Close the figure to free memory
    print(f"    [SAVED] Chart: {filepath}")


def save_table(df, filename):
    """
    Save a pandas DataFrame to the output/tables/ folder as CSV.

    Parameters:
        df       : pandas DataFrame
        filename : Name for the file (without extension, e.g. 'passenger_growth_pct')
    """
    filepath = os.path.join(TABLES_DIR, f"{filename}.csv")
    df.to_csv(filepath, index=False)
    print(f"    [SAVED] Table: {filepath}")


def format_number(n):
    """
    Format a number with commas for readability.
    Example: 1234567 -> '1,234,567'

    Parameters:
        n : A number (int or float)

    Returns:
        Formatted string
    """
    if isinstance(n, float):
        return f"{n:,.2f}"
    return f"{n:,}"


def growth_pct(old_value, new_value):
    """
    Calculate year-over-year growth percentage.

    Formula: ((new - old) / old) * 100

    Parameters:
        old_value : Previous period value
        new_value : Current period value

    Returns:
        Growth percentage as float, or None if old_value is 0
    """
    if old_value == 0:
        return None  # Cannot compute growth from zero
    return ((new_value - old_value) / old_value) * 100


def add_bar_labels(ax, fmt="{:,.0f}", fontsize=8, rotation=0):
    """
    Add value labels on top of each bar in a bar chart.

    Parameters:
        ax       : matplotlib Axes object with bar containers
        fmt      : Format string for the label (default: comma-separated integer)
        fontsize : Font size for labels
        rotation : Rotation angle for labels (useful for tall numbers)
    """
    for container in ax.containers:
        labels = [fmt.format(v) if v > 0 else "" for v in container.datavalues]
        ax.bar_label(container, labels=labels, fontsize=fontsize,
                     padding=3, rotation=rotation)


def print_section_header(title):
    """
    Print a formatted section header to the console.

    Parameters:
        title : Section title string
    """
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def incomplete_year_note(key):
    """
    Return a caveat note for incomplete data periods.

    Parameters:
        key : One of the keys in config.INCOMPLETE_DATA_NOTES

    Returns:
        String with the note, or empty string if key not found
    """
    from src.config import INCOMPLETE_DATA_NOTES
    return INCOMPLETE_DATA_NOTES.get(key, "")
