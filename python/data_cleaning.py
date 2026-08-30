import pandas as pd

df = pd.read_excel(
    "data/raw/table-1211-passenger-revenue-by-sector.ods",
    engine="odf",
    sheet_name="1211_Revenue_by_sector",
    header=5
)

df_annual = df.iloc[0:32].reset_index(drop=True)

df_annual = df_annual.rename(
    columns={
        "Time period": "time_period",
        "Franchised long distance operators(£ million)": "long_distance_revenue_m",
        "Franchised London and South East operators(£ million)": "london_southeast_revenue_m",
        "Franchised regional operators(£ million)": "regional_revenue_m",
        "Open access operators(£ million)[note 5]": "open_access_revenue_m",
        "Total passenger revenue(£ million)[note 7]": "total_revenue_m"
    }
)

revenue_columns = [
    "long_distance_revenue_m",
    "london_southeast_revenue_m",
    "regional_revenue_m",
    "open_access_revenue_m",
    "total_revenue_m"
]

df_annual[revenue_columns] = df_annual[revenue_columns].apply(
    pd.to_numeric,
    errors="coerce"
)

df_annual["financial_year"] = (
    df_annual["time_period"].str.split().str[1]
    + "/"
    + df_annual["time_period"].str.split().str[4].str[-2:]
)

df_annual["revenue_growth_pct"] = (
    df_annual["total_revenue_m"].pct_change() * 100
)

df_annual["revenue_change_m"] = (
    df_annual["total_revenue_m"].diff()
)

df_annual.to_csv(
    "data/processed/rail_revenue_annual.csv",
    index=False
)