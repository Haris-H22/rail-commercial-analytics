import pandas as pd

revenue = pd.read_csv(
    "data/processed/rail_revenue_annual.csv"
)

journeys = pd.read_csv(
    "data/processed/rail_journeys_annual.csv"
)

df = revenue.merge(
    journeys,
    on="financial_year",
    how="inner"
)

df["revenue_per_journey"] = (
    df["total_revenue_m"] / df["total_journeys_m"]
)

df["emr_revenue_share_pct"] = (
    df["emr_journeys_m"] / df["total_journeys_m"]
) * 100

latest_year = df.iloc[-1]

highest_revenue = df.loc[
    df["total_revenue_m"].idxmax(),
    ["financial_year", "total_revenue_m"]
]

lowest_revenue = df.loc[
    df["total_revenue_m"].idxmin(),
    ["financial_year", "total_revenue_m"]
]

largest_growth = df.loc[
    df["revenue_growth_pct"].idxmax(),
    ["financial_year", "total_revenue_m", "revenue_growth_pct"]
]

largest_decline = df.loc[
    df["revenue_growth_pct"].idxmin(),
    ["financial_year", "total_revenue_m", "revenue_growth_pct"]
]

pre_disruption_revenue = df.loc[
    df["financial_year"] == "2019/20",
    "total_revenue_m"
].iloc[0]

latest_revenue = latest_year["total_revenue_m"]

recovery_pct = (
    latest_revenue / pre_disruption_revenue
) * 100

revenue_gap_m = (
    pre_disruption_revenue - latest_revenue
)

sector_columns = {
    "Long Distance": "long_distance_revenue_m",
    "London & South East": "london_southeast_revenue_m",
    "Regional": "regional_revenue_m",
    "Open Access": "open_access_revenue_m"
}

latest_sector_revenue = {}

for sector, column in sector_columns.items():
    latest_sector_revenue[sector] = latest_year[column]

sector_revenue_share = {}

for sector, column in sector_columns.items():
    sector_revenue_share[sector] = (
        latest_year[column] / latest_revenue
    ) * 100

print("\n===== OVERALL REVENUE PERFORMANCE =====")

print(
    f"Latest revenue: "
    f"{latest_year['financial_year']} "
    f"£{latest_revenue:,.2f}m"
)

print(
    f"Latest YoY growth: "
    f"{latest_year['revenue_growth_pct']:.2f}%"
)

print(
    f"Latest YoY revenue change: "
    f"£{latest_year['revenue_change_m']:,.2f}m"
)

print(
    f"Highest revenue: "
    f"{highest_revenue['financial_year']} "
    f"£{highest_revenue['total_revenue_m']:,.2f}m"
)

print(
    f"Lowest revenue: "
    f"{lowest_revenue['financial_year']} "
    f"£{lowest_revenue['total_revenue_m']:,.2f}m"
)

print(
    f"Largest growth: "
    f"{largest_growth['financial_year']} "
    f"{largest_growth['revenue_growth_pct']:.2f}%"
)

print(
    f"Largest decline: "
    f"{largest_decline['financial_year']} "
    f"{largest_decline['revenue_growth_pct']:.2f}%"
)

print("\n===== RECOVERY PERFORMANCE =====")

print(
    f"2019/20 revenue: "
    f"£{pre_disruption_revenue:,.2f}m"
)

print(
    f"Latest revenue recovery: "
    f"{recovery_pct:.2f}%"
)

print(
    f"Revenue gap to 2019/20: "
    f"£{revenue_gap_m:,.2f}m"
)

print("\n===== LATEST SECTOR PERFORMANCE =====")

for sector, revenue_value in latest_sector_revenue.items():

    share = sector_revenue_share[sector]

    print(
        f"{sector}: "
        f"£{revenue_value:,.2f}m "
        f"({share:.2f}% of total)"
    )

print("\n===== JOURNEY PERFORMANCE =====")

print(
    f"Latest total journeys: "
    f"{latest_year['total_journeys_m']:,.2f}m"
)

print(
    f"Latest journeys growth: "
    f"{latest_year['journeys_growth_pct']:.2f}%"
)

print(
    f"Latest EMR journeys: "
    f"{latest_year['emr_journeys_m']:,.2f}m"
)

print(
    f"Latest EMR journeys growth: "
    f"{latest_year['emr_journeys_growth_pct']:.2f}%"
)

print(
    f"EMR market share: "
    f"{latest_year['emr_market_share_pct']:.2f}%"
)

print("\n===== REVENUE PER JOURNEY =====")

print(
    f"Latest revenue per passenger journey: "
    f"£{latest_year['revenue_per_journey']:.2f}"
)

print("\n===== DATASET =====")

print(
    f"Years analysed: "
    f"{df['financial_year'].iloc[0]} "
    f"to "
    f"{df['financial_year'].iloc[-1]}"
)

print(
    f"Rows analysed: {len(df)}"
)
df.to_csv(
    "data/processed/rail_commercial_analysis.csv",
    index=False
)