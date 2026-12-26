from pyspark.sql import functions as F


def create_airbnb_gold(df):
    """
    Transform Airbnb Silver data into an Amsterdam-focused
    Gold dataset for short-term rental analysis.
    """

    return (
        df
        .filter(F.col("city") == "Amsterdam")
        .select(
            F.col("postalCode").alias("postal_code"),
            F.col("latitude"),
            F.col("longitude"),
            F.col("room_type"),
            F.col("accommodates").alias("total_capacity"),
            F.col("bedrooms"),
            F.col("_source").alias("source"),
            (
                F.col("potentialDailyRevenueEUR") * 30
            ).alias("potential_monthly_revenue_eur"),
            F.col("_run_id"),
            F.col("_ingested_at")
        )
    )