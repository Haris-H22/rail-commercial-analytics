import pandas as pd

df = pd.read_excel(
    "data/raw/table-1223-passenger-journeys-by-operator.ods",
    engine="odf",
    sheet_name="1223_Journeys_by_operator",
    header=5
)

df_annual = df.iloc[0:15].reset_index(drop=True)

df_annual = df_annual.rename(
    columns={
        "Time period": "time_period",
        "East Midlands Railway(million)": "emr_journeys_m",
        "Total(million)[note 1]": "total_journeys_m"
    }
)

journey_columns = [
    "emr_journeys_m",
    "total_journeys_m"
]

df_annual[journey_columns] = df_annual[journey_columns].apply(
    pd.to_numeric,
    errors="coerce"
)

df_annual["financial_year"] = (
    df_annual["time_period"].str.split().str[1]
    + "/"
    + df_annual["time_period"].str.split().str[4].str[-2:]
)

df_annual["journeys_growth_pct"] = (
    df_annual["total_journeys_m"].pct_change() * 100
)

df_annual["journeys_change_m"] = (
    df_annual["total_journeys_m"].diff()
)

df_annual["emr_journeys_growth_pct"] = (
    df_annual["emr_journeys_m"].pct_change() * 100
)

df_annual["emr_journeys_change_m"] = (
    df_annual["emr_journeys_m"].diff()
)

df_annual["emr_market_share_pct"] = (
    df_annual["emr_journeys_m"]
    / df_annual["total_journeys_m"]
) * 100

df_annual.to_csv(
    "data/processed/rail_journeys_annual.csv",
    index=False
)