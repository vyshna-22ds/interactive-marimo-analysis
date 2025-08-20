# Interactive Marimo notebook (analysis.py)
# Email (as a comment, per spec): 22ds3000189@ds.study.iitm.ac.in
#
# How to run locally (optional):
#   uvx marimo new              # create a new notebook (optional)
#   uvx marimo edit analysis.py # open this notebook in Marimo editor
#   uvx marimo export analysis.py -o analysis.html  # export to HTML

import marimo as mo

app = mo.App()

# --- Cell 1: Title / context (no dependencies) ---------------------------------
@app.cell
def _(mo):
    """Self-documenting intro cell.
    This cell renders a title and explains what the notebook demonstrates.
    """
    mo.md(
        """
        # Interactive Data Analysis (Marimo)
        
        This notebook demonstrates **variable dependencies**, an **interactive slider** widget,
        and **dynamic markdown** that reacts to widget state.
        
        - Cells are **reactive**: when a dependency changes, downstream cells recompute.
        - Cells run **top-to-bottom** and cannot be run out of order (more reproducible).
        """
    )

# --- Cell 2: Imports / setup (provides dependencies to later cells) -------------
@app.cell
def _():
    """Provide shared libraries to downstream cells.
    Returning these variables makes them available as dependencies.
    """
    import numpy as np
    import pandas as pd
    RNG = np.random.default_rng(7)  # deterministic random generator
    return np, pd, RNG

# --- Cell 3: Data generation (depends on np, pd, RNG) ---------------------------
@app.cell
def _(np, pd, RNG):
    """Generate a simple synthetic dataset.
    Data flow: (np, RNG) -> df
    """
    n = 500
    x = RNG.normal(loc=0.0, scale=1.0, size=n)
    noise = RNG.normal(loc=0.0, scale=0.8, size=n)
    y = 2.0 * x + noise  # linear relationship with noise
    df = pd.DataFrame({"x": x, "y": y})
    return df

# --- Cell 4: Interactive widget (no data dependency) ----------------------------
@app.cell
def _(mo):
    """Create an interactive slider widget.
    Downstream cells will depend on `slider`.
    """
    slider = mo.ui.slider(10, 100, value=60, step=5, label="Sample size (% of rows)")
    mo.md("### Controls\nAdjust the sample size with the slider below:")
    slider  # show the widget
    return slider

# --- Cell 5: Derived data based on widget (depends on df, slider) ---------------
@app.cell
def _(df, slider):
    """Create a reactive sample of the data based on the slider.
    Data flow: df + slider.value -> sample
    """
    frac = slider.value / 100.0
    sample = df.sample(frac=frac, random_state=42)
    return frac, sample

# --- Cell 6: Analysis and dynamic markdown (depends on sample, frac, mo) --------
@app.cell
def _(sample, frac, mo):
    """Compute a correlation on the sampled data and render dynamic markdown.
    Data flow: sample -> (corr) -> dynamic markdown that reflects `frac` and `corr`.
    """
    corr = sample["x"].corr(sample["y"])  # Pearson correlation

    # Make a little spark-bar using emoji just for fun & visual feedback
    bars = "🟢" * max(1, int(frac * 20))  # 20 bars max when frac=1.0

    mo.md(
        f"""
        ## Relationship (reactive)
        - Using **{frac:.0%}** of the data → {bars}
        - Sample size: **{len(sample)}** rows
        - Pearson correlation **corr(x, y)** on the sample: **{corr:.3f}**

        _Tip: Move the slider and watch this cell update automatically._
        """
    )

# --- Cell 7: (Optional) Quick table preview (depends on sample, mo) -------------
@app.cell
def _(sample, mo):
    """Preview part of the sampled data (reactive to `slider`)."""
    mo.md("### Sample preview (first 5 rows)")
    sample.head()


if __name__ == "__main__":
    app.run()
