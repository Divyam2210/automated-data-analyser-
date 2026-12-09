# Automated Data Analyser

A Python-based command-line tool for automated data analysis, statistical exploration, and data visualisation.

This project was developed to practise Python programming, data manipulation, statistical analysis, and biological data interpretation using libraries such as Pandas, NumPy, Matplotlib, Seaborn, and SciPy.

## Features

### 1. Data Import
- Supports CSV, Excel (`.xlsx`), and JSON files.
- Handles file-loading errors.
- Provides an initial preview of the dataset.

### 2. Data Organisation
- Displays dataset dimensions and column data types.
- Separates numerical, categorical, and other columns.
- Identifies missing values.

### 3. Descriptive Statistics
For numerical columns:
- Mean
- Median
- Standard deviation
- Skewness
- Kurtosis
- Interquartile range (IQR)
- Potential outlier detection

For categorical columns:
- Frequency distribution
- Unique values
- Mode

### 4. Data Visualisation

Supports multiple visualisation techniques:

- Histogram
- Box plot
- Violin plot
- KDE plot
- Scatter plot
- Line plot
- Bar plot
- Count plot
- Pie chart
- Heatmap
- Pair plot

Also includes an option to display multiple plots in a dashboard.

### 5. Grouped Data Analysis
- Groups observations according to categorical variables.
- Calculates group-wise numerical means.
- Enables comparisons between experimental conditions.
- Visualises differences between groups.

### 6. Statistical Analysis

Includes statistical methods commonly used in biological data analysis:

- Standard Deviation (SD)
- Standard Error of the Mean (SEM)
- One-way ANOVA
- Tukey's Honestly Significant Difference (HSD) post-hoc test

These methods help investigate differences in measurements across experimental groups.

## Technologies Used

| Library | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| SciPy | Statistical testing |
| Statsmodels | Tukey HSD post-hoc analysis |

## Installation

Clone the repository:

```bash
git clone https://github.com/Divyam2210/automated-data-analyser.git
```

Navigate to the project directory:

```bash
cd automated-data-analyser
```

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scipy statsmodels openpyxl
```

Run the program:

```bash
python main.py
```

*Replace `main.py` with the actual Python filename if it differs.*

## Example: Biological Data Analysis

The project was tested using a synthetic gene-expression dataset containing measurements for:

- TP53
- BRCA1
- EGFR
- MYC
- GAPDH
- ACTB
- Cell viability

The dataset contains three experimental conditions:

- Control
- Drug A
- Drug B

One-way ANOVA was used to investigate differences in TP53 expression across the three conditions.

A Tukey HSD post-hoc test was then performed to identify which pairs of conditions showed statistically significant differences.

**Note:** The dataset used for this demonstration is synthetic and does not represent actual experimental or clinical findings.

## Learning Outcomes

Through this project, I gained practical experience in:

- Working with structured datasets using Pandas and NumPy.
- Building a modular command-line Python application.
- Performing exploratory data analysis (EDA).
- Creating statistical visualisations.
- Understanding and applying basic statistical tests.
- Interpreting ANOVA and post-hoc test results.
- Applying Python to biological datasets.

## Future Improvements

- Automated data-cleaning recommendations.
- More statistical tests, including t-tests and correlation analysis.
- Automated statistical report generation.
- Support for larger biological datasets.
- Differential gene-expression analysis using real biological data.

## Author

**Divyam Diwakar**

GitHub: [Divyam2210](https://github.com/Divyam2210)

---

*This project is part of my ongoing journey in Python programming, statistical analysis, and bioinformatics.*