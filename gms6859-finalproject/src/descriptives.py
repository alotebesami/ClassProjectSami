"""Functions for the descriptive tables."""
import pandas as pd


def count_table(series):
    """Count and percent for each category of one column."""
    counts = series.value_counts().sort_index()
    percent = (counts / counts.sum() * 100).round(1)
    return pd.DataFrame({"n": counts, "percent": percent})
