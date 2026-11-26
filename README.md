## Loan Portfolio Risk Analysis & Forecasting

### Overview

An end-to-end analysis of 38,576 US bank loans ($435.8M funded) covering loan quality, risk drivers, and funding performance. The project combines a Power BI dashboard (with SQL for data extraction) and a Python forecasting model that sets monthly funding targets and tracks them in a target-vs-actual scorecard.

![Screenshot 2024-07-28 020300](https://github.com/user-attachments/assets/1a1658d6-d619-466c-85c6-5395cffc155f)

![Screenshot 2024-07-28 021252](https://github.com/user-attachments/assets/f536476f-c701-43c5-a791-2ef326ea022d)

![Screenshot 2024-07-28 020851](https://github.com/user-attachments/assets/aa0b5ae2-0a5e-4dad-9aff-294790c11778)

### Key Findings

| Finding | Result |
|---|---|
| Portfolio size | 38,576 loans, $435.8M funded |
| Good-loan rate | 86.2% of loans repaid on schedule or current |
| Term risk | 60-month loans go bad at 2x the rate of 36-month loans (22.3% vs 10.7%) |
| Grade risk | Bad-loan rate rises from 5.7% (Grade A) to 31.3% (Grade G) |
| Riskiest purpose | Small business loans, 25.6% bad-loan rate |
| Largest purpose | Debt consolidation, 47% of applications |
| Funding growth | Monthly funding grew from $25.0M (Jan) to $54.0M (Dec 2021) |

### Forecasting & Target Setting

- **Model**: Holt's linear trend (exponential smoothing) on monthly funded amount, Jan to Dec 2021
- **Backtest**: trained on Jan to Sep, tested on Oct to Dec, **MAPE 8.9%**
- **Scorecard**: each month's target = one-month-ahead forecast from prior months; rolling MAPE 3.9%
- **Q1 2022 targets**: forecast as base target, +5% as stretch target
- **Finding**: actuals beat target for 4 straight months (Sep to Dec), peaking at +12.2% in December, a year-end acceleration a trend-only model can't capture; more history would allow adding seasonality

![Forecast & Scorecard](scorecard.png)

### Data Sources & Tools

- **Data**: US bank loan dataset (`financial_loan.csv`, 38,576 records, 2021)
- **Tools**: Power BI for the dashboard, SQL for data extraction and manipulation, Python (pandas, statsmodels, matplotlib) for forecasting and the scorecard

### Key Metrics

1. **Total Loan Applications**: The number of loan applications received.
2. **Total Amount Funded**: The total amount of money funded by the bank.
3. **Total Amount Received**: The total amount of money received back by the bank.
4. **Average Interest Rate**: The average interest rate across all loans.
5. **Average DTI (Debt-to-Income) Ratio**: The average DTI ratio of borrowers.

### Segmented Data Analysis

- **Loan Quality**:
  - Good Loans: Loans that are being repaid as per the schedule.
  - Bad Loans: Loans that are either in default or charged off.

- **Loan Applications Analysis**:
  - By Month, Term, Employment Length, Loan Purpose, Home Ownership, and State of Residence.

- **Regional Performance**: Areas with good and bad loan performance.
- **Bank Earnings**: Total amount earned from interest and fees.
- **Loan Grade**: Risk and interest rate by loan grade.
- **Loan Status**: Charged Off, Fully Paid, or Current.

### Project Structure

```
├── financial_loan.csv       # Source data
├── Project bank.pbix        # Power BI dashboard
├── forecast.py              # Holt's trend forecast, backtest, scorecard, Q1 targets
├── scorecard_chart.py       # Target-vs-actual chart
├── scorecard.png            # Chart output
└── outputs/                 # monthly_funding, backtest, scorecard, q1_2022_targets (CSV)
```

### How to Run

```bash
python3 -m pip install pandas numpy statsmodels matplotlib
python3 forecast.py
python3 scorecard_chart.py
```

### Insights & Usage

The dashboard and forecast help bank management, risk teams, and analysts understand loan patterns, set funding targets, and track performance against them. Term and grade findings support tighter risk-based pricing, while the scorecard flags when actual funding drifts from plan.

### Future Enhancements

- Add seasonality to the forecast once multi-year history is available.
- Forecast by segment (term, grade, purpose) for segment-level targets.
- Predict individual loan default risk with a classification model.
- Real-time data updates for dynamic reporting.