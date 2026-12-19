# Data dictionary

The primary dataset is `data/raw/tamilnadu_properties.csv`.

| Field | Description |
|---|---|
| listing_id | Stable identifier for the row |
| city | City or town |
| locality | Locality/neighbourhood |
| property_type | Apartment or independent house |
| bedrooms / bathrooms | Room counts, when available |
| builtup_area_sqft | Built-up area in square feet |
| land_area_sqft | Plot/land area in square feet, when available |
| asking_price_inr | Advertised asking price in INR |
| price_basis | Indicates asking-price basis |
| source_url | Public source page, where available |
| captured_date | Date captured |
| verification_status | Candidate, illustrative, or verified status |

## Interpretation notes
- Asking prices are not registered transaction prices.
- Blank values mean information was unavailable, not zero.
- Candidate records require manual verification.
- Synthetic/illustrative records are for interface and workflow demonstration only and must not be represented as real listings or used as market evidence.
- Respect source-site terms and access restrictions.
