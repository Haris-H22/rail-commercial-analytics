SELECT
    financial_year,
    total_revenue_m,
    revenue_growth_pct,
    revenue_change_m,
    total_journeys_m,
    journeys_growth_pct,
    revenue_per_journey
FROM rail_commercial
ORDER BY financial_year DESC
LIMIT 1;


SELECT
    financial_year,
    total_revenue_m
FROM rail_commercial
ORDER BY total_revenue_m DESC
LIMIT 1;


SELECT
    financial_year,
    total_revenue_m
FROM rail_commercial
ORDER BY total_revenue_m ASC
LIMIT 1;


SELECT
    financial_year,
    total_revenue_m,
    revenue_growth_pct
FROM rail_commercial
ORDER BY revenue_growth_pct DESC
LIMIT 1;


SELECT
    financial_year,
    total_revenue_m,
    revenue_growth_pct
FROM rail_commercial
ORDER BY revenue_growth_pct ASC
LIMIT 1;


SELECT
    financial_year,
    total_revenue_m,
    total_journeys_m,
    revenue_per_journey
FROM rail_commercial
ORDER BY financial_year;


SELECT
    financial_year,
    total_revenue_m,
    total_journeys_m,
    revenue_per_journey
FROM rail_commercial
WHERE financial_year >= '2019/20'
ORDER BY financial_year;


SELECT
    financial_year,
    emr_journeys_m,
    emr_journeys_growth_pct,
    emr_market_share_pct
FROM rail_commercial
ORDER BY financial_year;


SELECT
    financial_year,
    long_distance_revenue_m,
    london_southeast_revenue_m,
    regional_revenue_m,
    open_access_revenue_m,
    total_revenue_m
FROM rail_commercial
ORDER BY financial_year;


SELECT
    financial_year,
    total_revenue_m,
    revenue_growth_pct,
    total_journeys_m,
    journeys_growth_pct,
    revenue_per_journey
FROM rail_commercial
WHERE financial_year >= '2022/23'
ORDER BY financial_year;


SELECT
    financial_year,
    total_revenue_m,
    LAG(total_revenue_m) OVER (
        ORDER BY financial_year
        ) AS previous_year_revenue
FROM rail_commercial
ORDER BY financial_year;


SELECT
    financial_year,
    total_revenue_m,
    total_revenue_m -
    LAG(total_revenue_m) OVER (
        ORDER BY financial_year
        ) AS revenue_change_m
FROM rail_commercial
ORDER BY financial_year;


SELECT
    financial_year,
    total_journeys_m,
    total_journeys_m -
    LAG(total_journeys_m) OVER (
        ORDER BY financial_year
        ) AS journeys_change_m
FROM rail_commercial
ORDER BY financial_year;


SELECT
    financial_year,
    total_revenue_m,
    total_journeys_m,
    revenue_per_journey,
    revenue_growth_pct,
    journeys_growth_pct
FROM rail_commercial
WHERE financial_year >= '2019/20'
ORDER BY financial_year;


SELECT
    financial_year,
    emr_journeys_m,
    emr_journeys_growth_pct,
    emr_market_share_pct
FROM rail_commercial
WHERE financial_year >= '2019/20'
ORDER BY financial_year;


SELECT
    MAX(total_revenue_m) AS highest_revenue_m,
    MIN(total_revenue_m) AS lowest_revenue_m,
    AVG(total_revenue_m) AS average_revenue_m
FROM rail_commercial;


SELECT
    MAX(total_journeys_m) AS highest_journeys_m,
    MIN(total_journeys_m) AS lowest_journeys_m,
    AVG(total_journeys_m) AS average_journeys_m
FROM rail_commercial;


SELECT
    financial_year,
    total_revenue_m,
    revenue_growth_pct,
    CASE
        WHEN revenue_growth_pct >= 10 THEN 'High growth'
        WHEN revenue_growth_pct >= 0 THEN 'Positive growth'
        ELSE 'Decline'
        END AS growth_category
FROM rail_commercial
ORDER BY financial_year;