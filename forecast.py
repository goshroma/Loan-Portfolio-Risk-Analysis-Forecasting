import warnings
from pathlib import Path
import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

warnings.filterwarnings("ignore")
out = Path("outputs")
out.mkdir(exist_ok=True)

df = pd.read_csv("financial_loan.csv")
df["month"] = pd.to_datetime(df["issue_date"], dayfirst=True).dt.to_period("M").dt.to_timestamp()
s = df.groupby("month")["loan_amount"].sum().asfreq("MS")

def holt(series, steps):
    return ExponentialSmoothing(series, trend="add").fit().forecast(steps)

def mape(actual, pred):
    return float(np.mean(np.abs((actual - pred) / actual)) * 100)

train, test = s[:9], s[9:]
bt = holt(train, len(test))
bt_mape = mape(test, bt)

rows = []
for i in range(4, len(s)):
    target = float(holt(s[:i], 1).iloc[0])
    actual = float(s.iloc[i])
    rows.append({
        "month": s.index[i].strftime("%Y-%m"),
        "target": round(target),
        "actual": round(actual),
        "variance": round(actual - target),
        "variance_pct": round((actual - target) / target * 100, 1),
        "status": "Above target" if actual >= target else "Below target",
    })
scorecard = pd.DataFrame(rows)
roll_mape = float(np.mean(np.abs(scorecard["variance"] / scorecard["actual"])) * 100)

fc = holt(s, 3)
targets = pd.DataFrame({
    "month": fc.index.strftime("%Y-%m"),
    "forecast": fc.round().astype(int).values,
    "stretch_target": (fc * 1.05).round().astype(int).values,
})

s.rename("funded_amount").to_frame().assign(month=s.index.strftime("%Y-%m")).to_csv(out / "monthly_funding.csv", index=False)
pd.DataFrame({"month": test.index.strftime("%Y-%m"), "actual": test.values, "forecast": bt.round().astype(int).values}).to_csv(out / "backtest.csv", index=False)
scorecard.to_csv(out / "scorecard.csv", index=False)
targets.to_csv(out / "q1_2022_targets.csv", index=False)

print(f"Backtest MAPE (train Jan-Sep, test Oct-Dec): {bt_mape:.1f}%")
print(f"Rolling one-month-ahead MAPE (May-Dec): {roll_mape:.1f}%")
print("\nScorecard:\n", scorecard.to_string(index=False))
print("\nQ1 2022 targets:\n", targets.to_string(index=False))