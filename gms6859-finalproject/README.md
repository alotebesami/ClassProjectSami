# Weekly Study Hours and Emotional Exhaustion Among Medical Students

GMS 6859 Final Project · Abrar Gharawi & Sami Alotaibi · University of Florida, Fall 2026

## What this project is

**Research question:** Among medical students (curriculum years 1–6) in the Carrard et al. (2022) dataset, to what extent are weekly study hours associated with emotional exhaustion scores?

We describe the 886 students, plot both variables, fit a simple linear regression (`mbi_ex ~ stud_h`), and test the model on held-out data (80/20 split and 5-fold cross-validation).

**Main finding:** Students who studied more reported slightly higher emotional exhaustion: about 0.06 points per extra weekly hour (95% CI 0.04 to 0.08, p < 0.001). The association is weak (r = 0.19, R² = 0.035), and on unseen students the model predicts only a little better than guessing the average (test RMSE 5.16 vs. 5.34 points). The data are cross-sectional, so this is an association, not a cause.

## Data source

- **Dataset:** Carrard, V., et al. (2022). *Dataset for the paper "The relationship between medical students' empathy, mental health, and burnout: A cross-sectional study"* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.5702895
- **Original study:** Carrard, V., Bourquin, C., Berney, S., Schlegel, K., Gaume, J., Bart, P. A., Preisig, M., Schmid Mast, M., & Berney, A. (2022). The relationship between medical students' empathy, mental health, and burnout: A cross-sectional study. *Medical Teacher, 44*(12), 1392–1399. https://doi.org/10.1080/0142159X.2022.2098708
- **Also available on Kaggle** as "Medical Student Mental Health" (The Devastator): https://www.kaggle.com/datasets/thedevastator/medical-student-mental-health
- **License:** Creative Commons Attribution 4.0 (CC BY 4.0), which allows sharing with credit to the authors.
- **Access:** public and de-identified. No IRB approval or data use agreement is needed.

The raw data file and its codebook are included in `data/` and are never edited by hand. All cleaning is done in code.

## How to run (in order)

1. **Get the project:** clone this repository (or download it as a ZIP and unzip it).
2. **Install the packages** (Python 3.13 was used). In a terminal, inside the project folder:
   ```bash
   pip install -r requirements.txt
   ```
   You also need Jupyter, which comes with Anaconda (or install it with `pip install jupyterlab`).
3. **Check the data:** `data/` should contain `Data Carrard et al. 2022 MedTeach.csv` and `Codebook Carrard et al. 2022 MedTeach.csv`. If they are missing, download them from the Zenodo link above.
4. **Start Jupyter** from the project folder:
   ```bash
   jupyter lab
   ```
5. **Open `notebooks/final_analysis.ipynb`** and choose **Kernel → Restart Kernel and Run All Cells**. It runs top to bottom in under a minute.
6. **Find the outputs in `results/`:** every table (`.csv`) and figure (`.png`) is created by the notebook.

All paths are relative, and the random seed is fixed (`random_state = 42`), so you should get the same numbers.

## Project structure

```
gms6859-final-Gharawi/
├── README.md            this file
├── requirements.txt     packages and versions
├── AI_USE.md            how AI tools were used
├── data/                raw data and codebook (not edited)
├── notebooks/
│   └── final_analysis.ipynb   the full analysis
├── src/
│   ├── cleaning.py      load_raw(), clean_data(): loading and cleaning steps
│   ├── descriptives.py  count_table(): counts and percents for Table 1
│   └── plots.py         plot_histogram(): used twice for Figure 1
├── results/             tables and figures made by the notebook
└── docs/                final report (PDF)
```

## Outputs

| File | What it is |
|---|---|
| `results/cleaning_steps.csv` | Rows removed at each cleaning step |
| `results/table1_numeric.csv`, `results/table1_categories.csv` | Table 1: descriptive statistics |
| `results/figure1_histograms.png` | Figure 1: distributions of study hours and emotional exhaustion |
| `results/figure2_scatter.png` | Figure 2: scatterplot with regression line |
| `results/figure3_residuals.png` | Figure 3: residuals vs. fitted values |
| `results/table2_regression.csv` | Table 2: regression and test-set results |

## Contributions

Abrar Gharawi and Sami Alotaibi contributed equally to all parts of the project:

research question and proposal
data cleaning and analysis code (notebook and src/ functions)
figures and tables
report and presentation

Both authors reviewed and agreed on the final analysis and report.
