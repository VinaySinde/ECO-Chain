# EchoChain – Raw Dataset Pack

All datasets in this pack are **synthetic and generated for this portfolio project**. They are not real eBay listings, real manufacturer records, or real warranty/customer data.

## Files
- products_raw.csv — 10 product models
- bill_of_materials_raw.csv — component-level BOM
- warranty_claims_raw.csv — 480 simulated warranty claims
- secondary_market_listings_raw.csv — 1,200 simulated resale listings
- sales_volume_raw.csv — annual sales and return-rate records
- refurbishment_costs_raw.csv — repair cost and labor estimates
- data_dictionary.csv — dataset descriptions and key columns

## Suggested use
Keep these files unchanged in the raw/bronze layer. Profile missing values, inconsistent date formats, noisy product titles, condition labels and missing seller SKUs. Then clean them into silver tables, match listings to SKUs, join BOM and warranty records, calculate resale/refurbishment economics and create a Power BI dashboard.

Marketplace prices and warranty patterns are simulated examples, not real market benchmarks.
