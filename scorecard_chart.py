import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sc = pd.read_csv("outputs/scorecard.csv")
tg = pd.read_csv("outputs/q1_2022_targets.csv")
mf = pd.read_csv("outputs/monthly_funding.csv")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8), gridspec_kw={"height_ratios": [3, 2]})

ax1.plot(mf["month"], mf["funded_amount"] / 1e6, marker="o", color="#1f4e79", label="Actual")
ax1.plot(sc["month"], sc["target"] / 1e6, marker="o", linestyle="--", color="#c55a11", label="Target (1-month-ahead forecast)")
ax1.plot(tg["month"], tg["forecast"] / 1e6, marker="o", linestyle=":", color="#c55a11", label="Q1 2022 forecast")
ax1.plot(tg["month"], tg["stretch_target"] / 1e6, marker="^", linestyle=":", color="#548235", label="Q1 2022 stretch target (+5%)")
ax1.set_title("Monthly Funded Amount: Actual vs Target ($M)  |  Backtest MAPE 8.9%  |  Rolling MAPE 3.9%", fontsize=11)
ax1.set_ylabel("$M")
ax1.tick_params(axis="x", rotation=45)
ax1.grid(alpha=0.3)
ax1.legend(fontsize=9)

colors = ["#548235" if v >= 0 else "#c00000" for v in sc["variance_pct"]]
ax2.bar(sc["month"], sc["variance_pct"], color=colors)
for i, v in enumerate(sc["variance_pct"]):
    ax2.text(i, v + (0.4 if v >= 0 else -0.4), f"{v:+.1f}%", ha="center", va="bottom" if v >= 0 else "top", fontsize=9)
ax2.axhline(0, color="black", linewidth=0.8)
ax2.set_ylim(sc["variance_pct"].min() - 2.5, sc["variance_pct"].max() + 2.5)
ax2.set_title("Variance vs Target (%)", fontsize=11)
ax2.set_ylabel("%")
ax2.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("scorecard.png", dpi=150)
print("Saved scorecard.png")
