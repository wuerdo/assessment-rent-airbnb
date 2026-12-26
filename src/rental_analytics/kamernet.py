from pyspark.sql import functions as F


def create_kamernet_gold(df):
    """
    Transform Kamernet Silver data into an Amsterdam-focused
    Gold dataset for long-term rental analysis.
    """

    return (
        df
        .filter(
            (F.lower(F.trim(F.col("city"))) == "amsterdam") &
            (F.lower(F.trim(F.col("propertyType"))) != "anti-squat")
        )
        .withColumn(
            "postal_code",
            F.substring(F.trim(F.col("postalCode")), 1, 4)
        )
        .withColumn(
            "room_type",
            F.when(
                F.col("propertyType").isin("Apartment", "Studio"),
                "Entire home/apt"
            )
            .when(F.col("propertyType") == "Room", "Private room")
            .when(
                F.col("propertyType") == "Student residence",
                "Shared room"
            )
        )
        .withColumn(
            "bedrooms",
            F.when(F.col("propertyType") == "Room", 1)
            .when(F.col("areaSqm").isNull(), None)
            .when(F.col("areaSqm") < 40, 1)
            .when(F.col("areaSqm") < 70, 2)
            .when(F.col("areaSqm") < 100, 3)
            .when(F.col("areaSqm") < 140, 4)
            .otherwise(5)
        )
        .select(
            "postal_code",
            "latitude",
            "longitude",
            "room_type",
            "bedrooms",
            F.col("totalCapacity").alias("total_capacity"),
            F.col("rentEUR").alias("potential_monthly_revenue_eur"),
            F.col("_source").alias("source"),
            "_run_id",
            "_ingested_at"
        )
    )