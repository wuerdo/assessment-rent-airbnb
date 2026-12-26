
from pyspark.sql import SparkSession

from rental_analytics import create_kamernet_gold


def get_spark_session():
    return SparkSession.builder.getOrCreate()


def test_kamernet_gold_transformation():
    spark = get_spark_session()

    data = [
        ("Amsterdam", "Apartment", "1012AB", 85, 4, 1500.0, 52.0, 4.9, "kamernet", "run1", "2026-01-01"),
        ("Amsterdam", "Studio", "1013CD", 30, 2, 1000.0, 52.1, 4.8, "kamernet", "run1", "2026-01-01"),
        ("Amsterdam", "Room", "1014EF", 20, 1, 700.0, 52.2, 4.7, "kamernet", "run1", "2026-01-01"),
        ("Amsterdam", "Student residence", "1015GH", 25, 2, 600.0, 52.3, 4.6, "kamernet", "run1", "2026-01-01"),
        ("Amsterdam", "Anti-squat", "1016JK", 60, 2, 500.0, 52.4, 4.5, "kamernet", "run1", "2026-01-01"),
        ("Rotterdam", "Apartment", "3011AA", 90, 4, 1200.0, 51.9, 4.5, "kamernet", "run1", "2026-01-01"),
    ]

    columns = [
        "city",
        "propertyType",
        "postalCode",
        "areaSqm",
        "totalCapacity",
        "rentEUR",
        "latitude",
        "longitude",
        "_source",
        "_run_id",
        "_ingested_at",
    ]

    df = spark.createDataFrame(data, columns)
    result = create_kamernet_gold(df)

    rows = {row.postal_code: row for row in result.collect()}

    # Amsterdam-only filtering and Anti-squat exclusion
    assert len(rows) == 4
    assert "3011" not in rows
    assert "1016" not in rows

    # Property type mapping
    assert rows["1012"].room_type == "Entire home/apt"
    assert rows["1013"].room_type == "Entire home/apt"
    assert rows["1014"].room_type == "Private room"
    assert rows["1015"].room_type == "Shared room"

    # Bedroom estimation
    assert rows["1012"].bedrooms == 3
    assert rows["1013"].bedrooms == 1
    assert rows["1014"].bedrooms == 1

    # Revenue and capacity
    assert rows["1012"].potential_monthly_revenue_eur == 1500.0
    assert rows["1012"].total_capacity == 4

    # Metadata
    assert rows["1012"].source == "kamernet"
    assert rows["1012"]._run_id == "run1"


def test_kamernet_gold_output_columns():
    spark = get_spark_session()

    data = [
        ("Amsterdam", "Room", "1012AB", 20, 1, 700.0, 52.0, 4.9, "kamernet", "run1", "2026-01-01")
    ]

    columns = [
        "city",
        "propertyType",
        "postalCode",
        "areaSqm",
        "totalCapacity",
        "rentEUR",
        "latitude",
        "longitude",
        "_source",
        "_run_id",
        "_ingested_at",
    ]

    df = spark.createDataFrame(data, columns)
    result = create_kamernet_gold(df)

    expected_columns = [
        "postal_code",
        "latitude",
        "longitude",
        "room_type",
        "bedrooms",
        "total_capacity",
        "potential_monthly_revenue_eur",
        "source",
        "_run_id",
        "_ingested_at",
    ]

    assert result.columns == expected_columns
