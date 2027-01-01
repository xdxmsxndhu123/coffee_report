
# Data Cleaning Log – Brightside Outdoor

## 1. Customers (`customers.csv`)

| Check | Finding | Action taken | Rows affected |
|---|---|---|---:|
| Dataset shape | 6,008 rows and 6 columns | None | 0 |
| Duplicate customer IDs | No duplicate IDs found | None | 0 |
| Missing customer IDs | None found | None | 0 |
| Missing signup dates, acquisition channels and emails | None found | None | 0 |
| Missing regions | 168 missing values (2.8%) | Retained because region was not required for the analysis | 168 |
| Missing customer names | 6,000 missing values; data dictionary identifies this field as mostly blank | Retained because customer names were not required for the analysis | 6,000 |

## 2. Orders (`orders.csv`)

| Check | Finding | Action taken | Rows affected |
|---|---|---|---:|
| Dataset shape | 7,648 rows and 6 columns | None | 0 |
| Duplicate order IDs | No duplicate IDs found | None | 0 |
| Missing customer IDs, order dates, devices and shipping fees | None found | None | 0 |
| Missing discount codes | 6,817 blank values | Retained because blank values represent orders without a discount | 6,817 |
| Invalid customer references | All order customer IDs matched an existing customer | None | 0 |

## 3. Order Lines (`order_lines.csv`)

| Check | Finding | Action taken | Rows affected |
|---|---|---|---:|
| Dataset shape | 11,632 rows and 6 columns | None | 0 |
| Missing values | None found | None | 0 |
| Exact duplicate rows | 149 duplicate rows | Removed using `drop_duplicates()` | 149 |
| Duplicate line IDs | 150 excess occurrences initially identified; one conflicting line ID remained after exact duplicate removal | Investigated the conflicting record and retained the original data separately | 1 conflicting ID |
| Negative quantities | 20 rows contained a quantity of -1 | Excluded from sales calculations | 20 |
| Zero quantities | None found | None | 0 |
| Invalid order references | All order IDs matched an existing order | None | 0 |

**Additional investigation:** After exact duplicate rows were removed, line ID 300 still appeared twice with conflicting quantities of -1 and 2. There was insufficient evidence to determine which quantity was correct. The negative-quantity row was excluded from sales calculations, leaving no duplicate line IDs in the final sales lines.

## 4. Returns (`returns.xlsx`)

| Check | Finding | Action taken | Rows affected |
|---|---|---|---:|
| Dataset shape | 1,277 rows and 5 columns | None | 0 |
| Missing values | None found | None | 0 |
| Duplicate return IDs | No duplicate IDs found | None | 0 |
| Duplicate returned line IDs | No duplicate IDs found | None | 0 |
| Orphan returns | 15 return records referenced line IDs not found in the original order lines | Excluded from valid returns | 15 |
| Returns linked to negative-quantity rows | 2 returns were linked to rows excluded from sales calculations | Excluded from valid returns | 2 |

**Final result:** 1,260 valid return records remained after excluding 17 records: 15 orphan returns and 2 returns linked to negative-quantity rows.

## 5. Products (`products.json`)

| Check | Finding | Action taken | Rows affected |
|---|---|---|---:|
| Dataset shape | 64 products and 6 original columns | None | 0 |
| Duplicate product IDs | None found | None | 0 |
| Missing values | None found | None | 0 |
| Product price format | All 64 prices used the £ symbol and two decimal places | Removed currency symbols and converted prices to numeric values in a new column | 64 |
| Launch date format | All launch dates used the ISO date format | Converted launch dates to datetime values in a new column | 64 |
| Non-positive prices or costs | None found | None | 0 |
| Category inconsistencies | Lowercase variations were found | Standardised category names using title case | 8 |
| Product references | All order-line product IDs matched existing products | None | 0 |

## 6. Final Verification

After cleaning, the following datasets were used for analysis:

| Dataset | Final rows | Final columns |
|---|---:|---:|
| Customers | 6,008 | 6 |
| Orders | 7,648 | 6 |
| Products | 64 | 8 |
| Sales lines | 11,463 | 6 |
| Valid returns | 1,260 | 5 |

**Final checks confirmed:**

- No duplicate line IDs remained in the sales lines.
- No invalid return references remained in valid returns.
- All sales lines referenced valid orders and products.
- Original datasets were retained separately from the cleaned datasets.

**Note:** The conflicting line ID 300 could not be independently resolved. Negative-quantity rows were excluded from sales calculations rather than assumed to represent confirmed returns.
