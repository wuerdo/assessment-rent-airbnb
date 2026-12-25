# Kamernet – Long-Term Rental Analysis

## Dataset Purpose

Kamernet is the source dataset used to represent the long-term rental market.

The objective is to estimate the potential monthly rental revenue of different accommodation types across Amsterdam, enabling comparison with Airbnb's short-term rental market.

## Data Cleaning and Standardization

Several transformations were necessary to make the source data suitable for analysis.

### Monetary Values

Rental prices and associated costs were converted into numeric EUR values to support consistent analysis.

Although the dataset contains additional cost information, it was not incorporated into the revenue calculation. The available cost information was considered incomplete and insufficient for a reliable estimate of operating expenses.

The analysis therefore focuses on advertised rental revenue.

### Property Size

The original `areaSqm` values were converted into integers representing floor area in square metres.

### Capacity

The `roommates` and `matchCapacity` attributes were standardized into numeric capacity fields.

Missing, inconsistent and descriptive values required interpretation and normalization to produce comparable capacity information.

### Postal Codes

Dutch postcodes were validated and standardized. The first four digits were extracted to create the `postal_code` field used for geographic aggregation.

### Property Types

The original property types were standardized into three accommodation categories:

| Original property type | Standardized category |
|---|---|
| Apartment | Entire home/apt |
| Studio | Entire home/apt |
| Room | Private room |
| Student residence | Shared room |
| Anti-squat | Excluded |

Anti-squat listings were excluded from the Gold dataset to keep the analysis focused on the selected conventional rental categories.

## Bedroom Estimation

The source dataset does not provide sufficiently consistent bedroom information. Bedroom counts are therefore estimated using fixed floor-area thresholds.

| Floor area | Estimated bedrooms |
|---|---:|
| Below 40 m² | 1 |
| 40–69 m² | 2 |
| 70–99 m² | 3 |
| 100–139 m² | 4 |
| 140 m² or more | 5 |

Individual room listings are assigned one bedroom regardless of their recorded floor area.

These thresholds are analytical assumptions intended to create comparable property segments. They should not be interpreted as verified bedroom counts.

## Revenue Estimation

The advertised monthly rental price is used as the potential monthly revenue:

**Potential monthly revenue = Advertised monthly rent**

The model assumes continuous occupancy, reflecting the long-term tenancy business model.

Associated costs are excluded because the available information is incomplete. The resulting figures therefore represent gross rental revenue, not net income.

## Geographic Scope

Only listings located within Amsterdam are retained.

The analysis covers all Amsterdam postcodes represented in the dataset, without restricting the scope to a predefined selection of districts.

The resulting data is standardized to support comparison with Airbnb at postcode level.

## Analytical Limitations

- Advertised rent does not necessarily represent realized rental income.
- Vacancy periods and tenant turnover are not explicitly modelled.
- Operating costs, taxes and maintenance expenses are not deducted.
- Bedroom counts are estimated from floor area.
- Property acquisition prices are unavailable, preventing calculation of investment yields or returns.

## Role in the Overall Analysis

The Kamernet Gold dataset provides individual long-term rental revenue benchmarks.

These are aggregated by postcode, bedroom count and accommodation category to identify areas and property segments with potentially attractive rental revenue.

The results are compared with Airbnb to evaluate the relative gross revenue potential of the two rental strategies.