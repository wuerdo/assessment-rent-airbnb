# Airbnb – Short-Term Rental Analysis

## Dataset Purpose

The Airbnb dataset represents the short-term accommodation market.

The objective is to estimate potential monthly rental revenue across Amsterdam and compare it with the long-term rental benchmarks derived from Kamernet.

Unlike Kamernet, Airbnb provides advertised nightly prices rather than monthly rental prices. Additional transformations were therefore required to derive comparable monthly revenue estimates.

## Data Cleaning and Standardization

The source dataset was cleaned and standardized to support comparison with Kamernet.

### Monetary Values

Advertised prices were converted into numeric EUR values to enable calculations and aggregation.

### Room Types

Airbnb room types were standardized into three categories:

- Entire home/apt
- Private room
- Shared room

This classification aligns the Airbnb dataset with the standardized Kamernet categories.

### Bedrooms and Capacity

Missing or zero bedroom values were treated as one bedroom to maintain consistent property segmentation.

The `accommodates` attribute was retained as the total guest capacity.

### Geographic Enrichment

The original Airbnb dataset required postcode enrichment.

Listing latitude and longitude were matched against the geographic boundaries contained in `post_codes.geojson` to determine the corresponding Dutch postcode.

All listings were successfully matched to a postcode.

The first four digits of the postcode were extracted to create a standardized `postal_code` field for aggregation and comparison.

### Geographic Filtering

Only listings located within Amsterdam were retained for the Gold dataset.

## Revenue Estimation

The Airbnb revenue model uses advertised nightly prices to estimate potential daily revenue.

The calculation differs by accommodation type:

| Accommodation type | Daily revenue calculation |
|---|---|
| Entire home/apt | Advertised nightly price |
| Private room | Advertised nightly price × number of bedrooms |
| Shared room | Advertised nightly price × guest capacity |

Potential monthly revenue is then estimated by multiplying potential daily revenue by 30.

**Potential monthly revenue = Potential daily revenue × 30**

This approach assumes effectively 100% occupancy throughout the month.

The assumption is useful for establishing a theoretical revenue benchmark but is particularly optimistic for short-term accommodation.

## Analytical Limitations

The Airbnb revenue estimates should be interpreted as theoretical gross revenue under full occupancy, not expected realized earnings.

Important limitations include:

- **Occupancy:** The model assumes the property generates revenue every day. Actual occupancy depends on demand, location, seasonality and management quality.
- **Seasonality:** Differences in demand throughout the year are not modelled.
- **Booking gaps:** Empty nights between reservations are not accounted for.
- **Operating costs:** Cleaning, maintenance, taxes, platform commissions and other operating expenses are not deducted.
- **Acquisition costs:** Property purchase prices are unavailable, preventing calculation of investment yields or returns.
- **Advertised versus realized prices:** Advertised rates do not necessarily reflect the prices ultimately paid by guests or the revenue received by property owners.

## Role in the Overall Analysis

The Airbnb Gold dataset provides individual short-term rental revenue benchmarks.

These are aggregated by postcode, bedroom count and accommodation category to enable comparisons with Kamernet.

The resulting analysis helps identify areas and property segments where short-term letting may offer higher gross revenue potential than long-term rental agreements.