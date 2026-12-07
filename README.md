
# Small Business Loan Portfolio Analysis
[![Watch my Capstone Presentation](https://i.ytimg.com/vi/Q-rhrb1pG0M/hqdefault.jpg)](https://youtu.be/Q-rhrb1pG0M)

## Project Overview

This project analyzes a small business loan portfolio using Python. The goal is to better understand loan default risk, credit scores, industry profitability, and overall loan performance.

## Dataset

The original dataset contained 5,000 loans and 11 columns. After removing duplicate records, correcting errors, and handling missing values, the cleaned dataset contained 4,907 loans.

## Business Questions

1. Which industries have the highest loan default rates?
2. How do credit scores relate to loan default risk?
3. Which industries generate the most profit?
4. How are loans distributed across different loan statuses?

## Key Findings

- Restaurants had the highest default rate at 19.88%.
- Healthcare had the lowest default rate at 5.06%.
- Borrowers with credit scores below 600 had a default rate of 27.86%.
- Technology generated the most profit at approximately $1.92 million.
- The overall portfolio had a loss of approximately $1.24 million.

## Tools Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Visual Studio Code

## Project Files

- capstone_finance.py: Data cleaning and financial analysis code.
- data/: Original and cleaned datasets.
- charts/: Four charts showing the analysis results.
- finance_report.pdf: Written report and recommendations.

## How to Run

Install the required Python libraries:

    pip install pandas matplotlib seaborn

Run the Python script from the main project folder:

    python capstone_finance.py

The script cleans the dataset, prints the analysis results, and saves four charts in the charts folder.

## Conclusion

This project demonstrates how Python and data analysis can be used in finance to evaluate lending risk, identify financial patterns, and support business decisions.

## AI Disclosure

I used ChatGPT for Python syntax, troubleshooting, data analysis, chart creation, report writing, and presentation preparation.
