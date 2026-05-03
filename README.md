# Australian Bank Performance Analysis (Python Project)

## Overview
In this project, I analyzed the financial performance of 4 major Australian banks (CBA, Westpac, ANZ, NAB) using ROA and ROE over the last 5 years.

The goal was to understand which bank performs better in terms of profitability and efficiency using real financial data.

## Tools Used
- Python
- pandas
- matplotlib

## What I did
- collected and structured financial data
- cleaned the dataset (fixed year format and values)
- calculated ROA (Return on Assets) and ROE (Return on Equity)
- created graphs to visualize performance
- compared banks and identified best performers

## Visualizations

### ROE Comparison (2024)
![ROE Graph](roe_2024.png)

### ROA Trend (2020–2024)
![ROA Graph](roa_trend.png)

## Performance Analysis

### Profitability (ROE)
From the analysis, Commonwealth Bank (CBA) shows the highest ROE in 2024 and also strong average ROE across years, indicating strong profitability.

### Efficiency (ROA)
ROA trends show that banks operate in a similar range, but CBA and ANZ are more consistent in using their assets efficiently.

### Stability
- ANZ shows relatively stable performance over time
- Westpac shows more fluctuation, especially in 2020
- NAB shows gradual improvement after 2020

### Overall Insight
- CBA appears to be the strongest overall performer (high ROE + consistent ROA)
- ANZ is more stable
- Westpac is more volatile
- NAB is improving over time

## Key Finding
CBA is the best performing bank in 2024 based on ROE.

## Data Source
Data was manually extracted from official annual reports of:

- Commonwealth Bank: https://www.commbank.com.au/about-us/investors/annual-reports.html
- Westpac: https://www.westpac.com.au/about-westpac/investor-centre/
- ANZ: https://www.anz.com/shareholder/centre/
- NAB: https://www.nab.com.au/about-us/shareholder-centre

## How to Run
1. Make sure `bank_data.csv` is in the same folder
2. Install required libraries:
   pip install pandas matplotlib
3. Run:
   python analysis.py

## What I Learned
- how to work with real financial data
- how to clean and structure datasets
- how to calculate and interpret ROA and ROE
- how to visualize data using Python
- how to analyze performance instead of just plotting graphs

## Conclusion
This project helped me understand how financial data can be analyzed using Python and how to extract meaningful insights from it.
