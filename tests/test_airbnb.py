
from pyspark.sql import SparkSession

from rental_analytics import create_airbnb_gold


def get_spark_session():
    return SparkSession.builder.getOrCreate()


def test_airbnb_gold_transformation():
    spark = get_spark_session()

    data = [
        ("Amsterdam", "1012AB", 52.0, 4.9, "Entire home/apt", 4, 2, "airbnb", 100.0, "run1", "2026-01-01"),
        ("Amsterdam", "1013CD", 52.1, 4.8, "Private room", 2, 1, "airbnb", 60.0, "run1", "2026-01-01"),
        ("Amsterdam", "1014EF", 52.2, 4.7, "Shared room", 3, 1, "airbnb", 30.0, "run1", "2026-01-01"),
        ("Rotterdam", "3011AA", 51.9, 4.5, "Entire home/apt", 4, 2, "airbnb", 90.0, "run1", "2026-01-01"),
    ]

    columns = [
        "city",
        "postalCode",
        "latitude",
        "longitude",
        "room_type",
        "accommodates",
        "bedrooms",
        "_source",
        "potentialDailyRevenueEUR",
        "_run_id",
        "_ingested_at",
    ]

    df = spark.createDataFrame(data, columns)
    result = create_airbnb_gold(df)

    rows = {row.postal_code: row for row in result.collect()}

    # Amsterdam-only filtering
    assert len(rows) == 3
    assert "3011AA" not in rows

    # Room type preservation
    assert rows["1012AB"].room_type == "Entire home/apt"
    assert rows["1013CD"].room_type == "Private room"
    assert rows["1014EF"].room_type == "Shared room"

    # Monthly revenue = daily revenue * 30
    assert rows["1012AB"].potential_monthly_revenue_eur == 3000.0
    assert rows["1013CD"].potential_monthly_revenue_eur == 1800.0
    assert rows["1014EF"].potential_monthly_revenue_eur == 900.0

    # Capacity and bedrooms
    assert rows["1012AB"].total_capacity == 4
    assert rows["1012AB"].bedrooms == 2

    # Metadata
    assert rows["1012AB"].source == "airbnb"
    assert rows["1012AB"]._run_id == "run1"


def test_airbnb_gold_output_columns():
    spark = get_spark_session()

    data = [
        ("Amsterdam", "1012AB", 52.0, 4.9, "Entire home/apt", 4, 2, "airbnb", 100.0, "run1", "2026-01-01")
    ]

    columns = [
        "city",
        "postalCode",
        "latitude",
        "longitude",
        "room_type",
        "accommodates",
        "bedrooms",
        "_source",
        "potentialDailyRevenueEUR",
        "_run_id",
        "_ingested_at",
    ]

    df = spark.createDataFrame(data, columns)
    result = create_airbnb_gold(df)

    expected_columns = [
        "postal_code",
        "latitude",
        "longitude",
        "room_type",
        "total_capacity",
        "bedrooms",
        "source",
        "potential_monthly_revenue_eur",
        "_run_id",
        "_ingested_at",
    ]

    assert result.columns == expected_columns
