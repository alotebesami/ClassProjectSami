"""Plot functions used more than once in the notebook."""

BAR_COLOR = "#4C72B0"


def plot_histogram(ax, values, xlabel, title, bins=20):
    """Draw a histogram of one numeric column on `ax`, with a dashed line at the median."""
    ax.hist(values, bins=bins, color=BAR_COLOR, edgecolor="white")

    median = values.median()
    ax.axvline(median, color="black", linestyle="--", linewidth=1.5,
               label=f"Median = {median:.0f}")

    ax.set_xlabel(xlabel)
    ax.set_ylabel("Number of students")
    ax.set_title(title)
    ax.legend()
