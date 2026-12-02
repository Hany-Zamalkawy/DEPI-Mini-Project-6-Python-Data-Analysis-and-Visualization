# Mini-Project 6: Python Data Analysis and Visualization

This project explores the Auto MPG cars dataset with Python, Pandas, NumPy, and Matplotlib. The analysis cleans and summarizes the data, compares fuel efficiency across car attributes, studies numeric correlations, flags horsepower outliers, and produces visualizations and recommendations.

## Contents

- `answer/Mini_Project_6_Code.py` — analysis and plotting script.
- `answer/Mini_Project_6_Report.docx` — written EDA, correlation findings, insights, and recommendations.
- `answer/5_correlation.png` — correlation matrix figure included in the supplied answer archive.
- `docs/Mini_python.pdf` — assignment brief.
- `requirements.txt` — Python packages used by the script.

## Dataset

The script reads `cars.csv` from the repository root. That dataset was not included in the supplied files, so add the task dataset there before running the script.

## Run

Install the packages in `requirements.txt`, place `cars.csv` in the project root, then run:

```bash
python answer/Mini_Project_6_Code.py
```

The script writes a cleaned CSV named `cars_clean.csv` and seven figures under `fig/`.
