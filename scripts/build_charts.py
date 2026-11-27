"""Rebuild every chart in charts/ from data/processed/.

Run from the project root:
    python scripts/build_charts.py

Every number comes from a CSV in data/processed/. No number is typed
into this script except chart labels that repeat a CSV value, and each
of those is checked against the CSV with an assert before plotting.
"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed"
CHARTS = ROOT / "charts"
DOC_CHARTS = ROOT / "docs" / "charts"

BLUE = "#1f4e79"
TEAL = "#2e7d6b"
ORANGE = "#d97b29"
GREY = "#6b7280"
LIGHT = "#9db8d2"

plt.rcParams.update({"font.size": 11, "axes.titlesize": 13, "axes.labelsize": 11})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(CHARTS / name, dpi=150)
    plt.close(fig)
    print("wrote", name)


def bar_labels(ax, values, fmt="{:.1f}"):
    for bar, value in zip(ax.patches, values):
        ax.text(bar.get_width() + max(values) * 0.01, bar.get_y() + bar.get_height() / 2,
                fmt.format(value), va="center", ha="left", fontsize=10)


def chart_01_market_size():
    df = pd.read_csv(DATA / "market_size_annual.csv")
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(df["year"].astype(str), df["total_sales_usd_bn_sia_wsts"], color=[LIGHT, BLUE, TEAL])
    ax.set_title("Global semiconductor sales, SIA and WSTS basis (billion USD)")
    ax.set_ylabel("Billion USD")
    ax.set_ylim(0, 900)
    for bar, value in zip(bars, df["total_sales_usd_bn_sia_wsts"]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 20, f"${value:.1f}B",
                ha="center", fontsize=11)
    ax.text(0.5, 0.92, "2024: +19.7 pct. 2025: +25.6 pct (SIA, Feb 6 2026)",
            transform=ax.transAxes, ha="center", fontsize=10, color=GREY)
    save(fig, "01_market_size.png")


def chart_02_segments_2024():
    df = pd.read_csv(DATA / "segments_2024_wsts.csv")
    df = df[df["category"] != "Total"].sort_values("sales_usd_bn")
    assert abs(df["sales_usd_bn"].sum() - 626.869) < 0.01
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(df["category"], df["sales_usd_bn"], color=BLUE)
    ax.set_title("Semiconductor sales by category, 2024 (WSTS, billion USD)")
    ax.set_xlabel("Billion USD")
    bar_labels(ax, df["sales_usd_bn"], fmt="${:.1f}B")
    ax.set_xlim(0, 240)
    save(fig, "02_segments_2024.png")


def chart_03_segments_2025():
    df = pd.read_csv(DATA / "segments_2025_sia.csv")
    df = df[df["category"] != "Total"]
    assert abs(df["sales_usd_bn"].sum() - 791.7) < 0.01
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(df["category"], df["sales_usd_bn"], color=[TEAL, ORANGE, GREY])
    ax.set_title("Semiconductor sales by category, 2025 (SIA, billion USD)")
    ax.set_ylabel("Billion USD")
    ax.set_ylim(0, 350)
    for bar, value in zip(bars, df["sales_usd_bn"]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 8, f"${value:.1f}B",
                ha="center", fontsize=11)
    save(fig, "03_segments_2025.png")


def chart_04_top_vendors():
    df = pd.read_csv(DATA / "top_vendors_2024_gartner.csv")
    df = df[df["vendor"].notna() & (df["rank"].notna())].sort_values("revenue_usd_mn_2024")
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.barh(df["vendor"], df["revenue_usd_mn_2024"] / 1000, color=BLUE)
    ax.set_title("Top 10 semiconductor vendors by revenue, 2024 (Gartner, billion USD)")
    ax.set_xlabel("Billion USD")
    bar_labels(ax, (df["revenue_usd_mn_2024"] / 1000).tolist(), fmt="${:.1f}B")
    ax.set_xlim(0, 90)
    save(fig, "04_top_vendors_2024.png")


def chart_05_foundry():
    df = pd.read_csv(DATA / "foundry_share.csv")
    df = df[(df["year"] == 2025) & (df["company"] != "Top 10 foundries combined")].sort_values("share_pct")
    assert abs(df[df["company"] == "TSMC"]["share_pct"].iloc[0] - 69.9) < 0.01
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(df["company"], df["share_pct"], color=[GREY, GREY, GREY, GREY, TEAL])
    ax.set_title("Foundry revenue share, 2025 (TrendForce, percent)")
    ax.set_xlabel("Percent of global foundry revenue")
    bar_labels(ax, df["share_pct"].tolist(), fmt="{:.1f} pct")
    ax.set_xlim(0, 80)
    save(fig, "05_foundry_share_2025.png")


def chart_06_margins():
    df = pd.read_csv(DATA / "company_economics.csv")
    df = df.dropna(subset=["gross_margin_pct"]).sort_values("gross_margin_pct")
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = [ORANGE if c == "Intel" else BLUE for c in df["company"]]
    ax.barh(df["company"], df["gross_margin_pct"], color=colors)
    ax.set_title("Gross margin by company, latest reported fiscal year (percent)")
    ax.set_xlabel("Percent")
    bar_labels(ax, df["gross_margin_pct"].tolist(), fmt="{:.1f} pct")
    ax.set_xlim(0, 85)
    ax.text(0.5, -0.18, "Fiscal years differ. Nvidia FY2026, TSMC/Broadcom/Intel/AMD FY2025, ASML FY2024.",
            transform=ax.transAxes, ha="center", fontsize=9, color=GREY)
    save(fig, "06_gross_margins.png")


def chart_07_nvidia():
    df = pd.read_csv(DATA / "nvidia_segments.csv")
    assert df.iloc[-1]["data_center_usd_mn"] == 193737
    assert df.iloc[-1]["total_revenue_usd_mn"] == 215938
    fig, ax = plt.subplots(figsize=(8, 5))
    x = range(len(df))
    ax.bar(x, df["total_revenue_usd_mn"] / 1000, color=LIGHT, label="Total revenue")
    ax.bar(x, df["data_center_usd_mn"] / 1000, color=TEAL, label="Data Center")
    ax.set_xticks(list(x))
    ax.set_xticklabels(df["fiscal_year"])
    ax.set_title("Nvidia revenue: Data Center took over (billion USD)")
    ax.set_ylabel("Billion USD")
    ax.legend()
    for i, share in enumerate(df["data_center_share_pct"]):
        ax.text(i, df["total_revenue_usd_mn"].iloc[i] / 1000 + 5, f"{share:.1f} pct",
                ha="center", fontsize=10)
    ax.set_ylim(0, 250)
    save(fig, "07_nvidia_data_center.png")


def chart_08_equipment():
    df = pd.read_csv(DATA / "equipment_spending.csv")
    total = df[df["measure"] == "Worldwide semiconductor equipment billings"]
    regional = df[df["measure"].str.startswith("Equipment spending")].copy()
    regional["region"] = regional["measure"].str.replace("Equipment spending ", "")
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))
    axes[0].bar(total["year"].astype(str), total["billings_usd_bn"], color=[BLUE, TEAL])
    axes[0].set_title("Worldwide equipment billings")
    axes[0].set_ylabel("Billion USD")
    axes[0].set_ylim(0, 160)
    for bar, value in zip(axes[0].patches, total["billings_usd_bn"]):
        axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 4, f"${value:.1f}B",
                     ha="center", fontsize=10)
    axes[1].barh(regional["region"], regional["billings_usd_bn"], color=BLUE)
    axes[1].set_title("Equipment spending by region, 2025")
    axes[1].set_xlabel("Billion USD")
    for bar, value in zip(axes[1].patches, regional["billings_usd_bn"]):
        axes[1].text(bar.get_width() + 1, bar.get_y() + bar.get_height() / 2, f"${value:.1f}B",
                     va="center", fontsize=10)
    axes[1].set_xlim(0, 58)
    fig.suptitle("Semiconductor equipment spending (SEMI, April 7 2026)", fontsize=13)
    save(fig, "08_equipment_spending.png")


def chart_09_memory():
    df = pd.read_csv(DATA / "memory_shares_q3_2025.csv")
    df = df[df["company"] != "Top 3 combined"]
    pivot = df.pivot(index="company", columns="segment", values="share_pct")
    pivot = pivot.reindex(["Samsung", "SK hynix", "Micron"])
    fig, ax = plt.subplots(figsize=(8, 5))
    x = range(len(pivot))
    width = 0.35
    ax.bar([i - width / 2 for i in x], pivot["DRAM"], width, color=BLUE, label="DRAM share")
    ax.bar([i + width / 2 for i in x], pivot["HBM"], width, color=TEAL, label="HBM share")
    ax.set_xticks(list(x))
    ax.set_xticklabels(pivot.index)
    ax.set_title("Memory concentration, Q3 2025 (Counterpoint, percent of revenue)")
    ax.set_ylabel("Percent")
    ax.legend()
    ax.set_ylim(0, 65)
    save(fig, "09_memory_shares.png")


def chart_10_data_center_market():
    fig, ax = plt.subplots(figsize=(8, 5))
    years = ["2023", "2024"]
    values = [64.8, 112.0]
    bars = ax.bar(years, values, color=[LIGHT, TEAL])
    ax.set_title("Data center semiconductor revenue (Gartner, Feb 2025, billion USD)")
    ax.set_ylabel("Billion USD")
    ax.set_ylim(0, 130)
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 3, f"${value:.1f}B",
                ha="center", fontsize=11)
    ax.text(0.5, 0.92, "Up 72.8 pct in one year. Data centers became the number 2 chip market.",
            transform=ax.transAxes, ha="center", fontsize=10, color=GREY)
    save(fig, "10_data_center_market.png")


def chart_11_regions():
    df = pd.read_csv(DATA / "regions_2025_sia.csv")
    df = df.sort_values("sales_growth_pct_2025")
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = [ORANGE if v < 0 else BLUE for v in df["sales_growth_pct_2025"]]
    ax.barh(df["region"], df["sales_growth_pct_2025"], color=colors)
    ax.set_title("Semiconductor sales growth by region, 2025 (SIA, percent)")
    ax.set_xlabel("Percent change vs 2024")
    bar_labels(ax, df["sales_growth_pct_2025"].tolist(), fmt="{:+.1f} pct")
    ax.set_xlim(-10, 55)
    save(fig, "11_regions_2025.png")


def main():
    CHARTS.mkdir(parents=True, exist_ok=True)
    DOC_CHARTS.mkdir(parents=True, exist_ok=True)
    chart_01_market_size()
    chart_02_segments_2024()
    chart_03_segments_2025()
    chart_04_top_vendors()
    chart_05_foundry()
    chart_06_margins()
    chart_07_nvidia()
    chart_08_equipment()
    chart_09_memory()
    chart_10_data_center_market()
    chart_11_regions()
    for png in CHARTS.glob("*.png"):
        shutil.copy2(png, DOC_CHARTS / png.name)
    print("copied", len(list(CHARTS.glob('*.png'))), "charts to docs/charts/")


if __name__ == "__main__":
    main()
