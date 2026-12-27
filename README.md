# Amsterdam Rental Market Investment Analysis

## Project Overview

The objective of this project is to identify investment opportunities in Amsterdam's residential property market by comparing the revenue potential of two rental strategies:

- **Long-term letting:** Renting accommodation through Kamernet.
- **Short-term letting:** Renting accommodation through Airbnb.

The analysis aims to identify attractive Amsterdam postcodes and determine which rental strategy offers higher potential gross revenue for different property types and bedroom configurations.

The intended use is to provide an initial benchmark for evaluating actual property investment opportunities. For example, an investor considering purchasing a two-bedroom apartment in a particular Amsterdam postcode can use the estimated rental revenue for comparable properties to assess its potential earning capacity.

## Analytical Approach

The project combines two datasets with different levels of detail and different rental business models.

Airbnb provides information about short-term accommodation and advertised nightly rates, while Kamernet provides information about long-term rental listings and advertised monthly rents.

The datasets were cleaned and standardized to enable comparison across three accommodation categories:

- Entire home/apt
- Private room
- Shared room

Bedroom counts and geographic information were also standardized to support comparisons across comparable market segments.

The analysis focuses exclusively on listings located within Amsterdam and covers all postcodes for which listing data is available.

## Data Architecture

The project follows the Medallion Architecture:

| Layer | Purpose |
|---|---|
| Bronze | Preserve source archives in a Unity Catalog Volume and store ingested datasets as Delta tables. |
| Silver | Normalize postcode geometry, clean and standardize listings, and enrich datasets for analysis. |
| Gold | Produce Amsterdam-specific, analysis-ready datasets for individual listings and aggregated revenue analysis. |

Airbnb listings required geographic enrichment using `post_codes.geojson`. Listing coordinates were used to determine the corresponding Dutch postcodes.

Kamernet already contained postcode information.

## Project Structure

```text
assessment-rent-airbnb/
├── data/                  # Source datasets
├── docs/                  # Dataset and methodology documentation
├── notebooks/             # Databricks pipeline notebooks
├── scratch/               # Exploratory notebooks
├── visualization/         # Visualization assets
├── resources/
│   └── rental_pipeline_job.yml
├── src/
│   └── rental_analytics/
│       ├── __init__.py
│       ├── airbnb.py
│       └── kamernet.py
├── tests/
│   ├── __init__.py
│   ├── test_airbnb.py
│   └── test_kamernet.py
├── dist/                  # Built Python wheel
├── databricks.yml
├── pyproject.toml
└── README.md
```

## Analytical Outputs

The project produces datasets at two levels of detail:

**1. Individual listings**

Separate Gold datasets for Airbnb and Kamernet, retaining individual listing characteristics and estimated monthly revenue.

**2. Aggregated market segments**

Average potential monthly revenue grouped by:

- Amsterdam postcode
- Number of bedrooms
- Accommodation type

These outputs enable comparisons between long-term and short-term rental strategies across comparable property segments.

**3. Geographic visualization**

A map-based visualization illustrates how potential rental revenue varies across Amsterdam postcodes, accommodation categories and bedroom counts. It provides a geographic perspective on the relative earning potential of different areas and rental strategies.

## Revenue Estimation

The analysis focuses on potential gross rental revenue rather than net investment returns.

Kamernet uses advertised monthly rental prices as the basis for monthly revenue estimates.

Airbnb uses estimated daily revenue multiplied by 30 to calculate potential monthly revenue.

Both approaches assume effectively continuous occupancy. This assumption is more plausible for long-term rentals, where tenancy agreements generally result in fewer vacancy periods. For Airbnb, it represents a theoretical full-occupancy scenario rather than a realistic forecast of realized revenue.

## Testing

The Gold transformation logic is separated from the notebooks into a reusable Python package under `src/rental_analytics/`.

Unit tests are included for both Kamernet and Airbnb transformations:

- Validation of Amsterdam filtering.
- Validation of property and accommodation categories.
- Validation of monthly revenue calculations.
- Validation of output columns and selected metadata fields.

The tests were executed in the Databricks environment using the project's test runner notebook.

## Deployment and Orchestration

The pipeline is packaged as a Python wheel and deployed using **Databricks Asset Bundles**.

The bundle configuration is workspace-independent: workspace connection details are supplied through the Databricks CLI authentication context rather than hardcoded in the project configuration.

The job runs on Databricks Serverless Compute and orchestrates the pipeline through task dependencies.

### Pipeline execution

| Task | Notebook | Dependency |
|---|---|---|
| File extraction | `00_extracting_files` | — |
| Bronze ingestion | `01_bronze_ingestion` | File extraction |
| Postcode Silver normalization | `02_silver_post_codes` | Bronze ingestion |
| Silver Kamernet | `03_silver_kamernet` | Bronze ingestion |
| Silver Airbnb | `04_silver_airbnb` | Bronze ingestion and Silver postcode normalization |
| Gold Kamernet | `05_gold_kamernet` | Silver Kamernet |
| Gold Airbnb | `06_gold_airbnb` | Silver Airbnb |
| Parquet export | `07_export_parquet` | Both Gold tasks |

The Silver and Gold branches can execute independently, while the export task waits for both Gold transformations to finish.

## Runbook

### Prerequisites

- Python 3.11 and Java 17 for running the local Spark tests.
- Databricks CLI installed and authenticated to the intended workspace. Use a named CLI profile when working with more than one workspace.
- A workspace identity with permission to deploy and run the bundle, create the `rental_analytics` catalog, create and write Unity Catalog schemas and volumes, and read the uploaded project data. Catalog creation requires the `CREATE CATALOG` privilege on the metastore; if the identity lacks it, have an administrator create the catalog before running the job.
- The extraction notebook creates the `rental_analytics` catalog when needed, then creates the `raw` schema and `source_files` volume. Downstream tasks create the `bronze`, `silver`, and `gold` schemas.
- The source archives under `data/` present in the bundle workspace at the paths expected by `00_extracting_files.ipynb`.

### Run locally

From the repository root, install the project and test dependencies and run the standard test suite:

```bash
python -m pip install pytest
python -m pip install -e '.[test]'
python -m pytest -q
```
Tests use the local PySpark runtime; they do not require a Databricks workspace.

When running the tests from Databricks Workspace Files, run them from the project root with local Spark bound to loopback. Disabling bytecode and pytest cache writes also avoids cache directory errors in Workspace Files:

```bash
SPARK_LOCAL_IP=127.0.0.1 PYTHONDONTWRITEBYTECODE=1 python -m pytest -q -p no:cacheprovider --assert=plain
```

### Deploy and run in Databricks

Select the CLI profile for the target workspace. Set `warehouse_id` to the ID of a SQL warehouse that dashboard viewers can use, then validate, deploy, and start the job:

```bash
export BUNDLE_VAR_warehouse_id="<sql-warehouse-id>"
databricks bundle validate
databricks bundle deploy
databricks bundle run rental_pipeline
```

Find the warehouse ID in the SQL Warehouses page in the Databricks workspace. The same variable must be available when running each bundle command.

The bundle also deploys the `Amsterdam Rental` AI/BI dashboard from `visualization/Amsterdam Rental.lvdash.json`. Dashboard viewers need permission to query the referenced Gold tables, and the dashboard must be connected to a SQL warehouse in the workspace.

The bundle job is configured with one concurrent run at a time. The extraction task creates a run ID and passes it to downstream tasks. Bronze, Silver, and Gold process that same ID, and each data table is fully overwritten with the current run’s output. The ingestion version table and versioned source archives remain available for lineage and recovery. Repairing a failed task reuses the original job run’s source version and overwrites that task’s output table. To rerun the full pipeline from the source archives, start a new bundle run; extraction will create a new run ID.

### Monitor and recover

Follow the Databricks job run page for task status and logs. The expected order is extraction, Bronze ingestion, the three Silver tasks, the two Gold tasks, then Parquet export. The postcode GeoJSON is kept in the versioned source Volume; its normalized form is written to `rental_analytics.silver.post_codes`. Investigate the first failed task before retrying downstream tasks.

The Silver tasks fail the pipeline if a row has missing or out-of-range latitude or longitude. Correct or replace the source data before starting a new full run. Other Silver quality flags remain informational.

The ingestion version table is `rental_analytics.raw.ingestion_versions`. Its `SUCCESS` status means the archive was copied and extracted successfully; it does not mean all downstream tasks completed. Bronze and downstream Delta tables retain `_run_id` lineage for the current table contents; historical source files and extraction records remain in the raw Volume and ingestion version table.

### Outputs

The pipeline writes managed Delta tables under `rental_analytics.bronze`, `rental_analytics.silver`, and `rental_analytics.gold`. The final task also exports listing-level and postcode-average Parquet files using the existing export notebook. Its destination is derived from the notebook working directory; verify that destination is available and writable on the job compute before relying on the files outside Databricks. Additionally, there's a two-page visualization with summary figures and an analysis page for looking listings of a specific postal code, bedroom count and property type combinations.

![image_1798344886752.png](./image_1798344886752.png "image_1798344886752.png")

## Limitations

The datasets provide a useful basis for comparing rental revenue potential, but they are insufficient to establish the overall profitability of a property investment.

Key limitations include:

- **Occupancy:** Airbnb revenue is calculated under a full-occupancy assumption. Actual earnings depend on booking rates, seasonality, management quality and pricing strategy.
- **Operating costs:** Taxes, maintenance, cleaning, platform commissions and other fixed and variable costs are not fully represented. Kamernet provides more cost information, but it is still incomplete.
- **Acquisition costs:** Property purchase prices are unavailable, preventing reliable calculations of investment yield or return on investment.
- **Source comparability:** Airbnb and Kamernet provide different levels of detail. Standardization improves comparability but cannot eliminate all differences between the underlying datasets.
- **Bedroom estimates:** Kamernet bedroom counts are inferred from floor area rather than verified bedroom information.

Consequently, the results should be interpreted as indicative gross revenue benchmarks for market screening, not as definitive investment recommendations or profitability forecasts.

## Conclusion

The project provides a structured comparison of the earning potential of long-term and short-term rental strategies across Amsterdam.

By combining individual listings, postcode-level revenue benchmarks and geographic visualization, it offers a starting point for identifying promising market segments and evaluating actual property opportunities once acquisition prices and more detailed operating cost information become available.
