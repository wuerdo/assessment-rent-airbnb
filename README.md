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
| Bronze | Preserve the original source datasets and geographic reference data. |
| Silver | Clean, standardize and enrich the datasets, addressing data quality issues and making the two sources more comparable. |
| Gold | Produce Amsterdam-specific, analysis-ready datasets for individual listings and aggregated revenue analysis. |

Airbnb listings required geographic enrichment using postcode boundaries from `post_codes.geojson`. Listing coordinates were used to determine the corresponding Dutch postcodes.

Kamernet already contained postcode information.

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