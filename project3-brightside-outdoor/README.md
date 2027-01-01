 # Customer Retetion: Email delivers the strongest customer value

Brightside Outdoor (fictional) Head of Marketing asked: “Which acquisition channels bring customers who come back, and where should we put more of next year's marketing budget?”

Using customer, order, order-line, product and returns data covering from Januaray 2024 to December 2025, I recommend maintaing Email and Paid Search for their unique strengths, while testing a controlled increase investment in Social.

## Key Findings:
- **Acquisition Volume:** Paid Search attracted the most customers, accounting for 34.90% of customers, and generated the highest total revenue of £444,325.85 (32.93% of revenue).
- **Customer Retention:** Email achieved the highest 90-day repeat purchase rate at 40.63%, compared with the overall rate of 22.94%. Social had the lowest rate at 13.16%.
- **Revenue per Customer:** Email generated the highest revenue per acquiried customer at £269.97 compared to Social with £205.21.

## Recommendation:

Maintain Email because it delivers the strongest repeat purchase rate and revenue per customer. Keep Paid Search because it generates the highest customer volume and total revenue. Run a controlled Social investment test and assess its performance using customer acquisition, repeat purchase rate, revenue per customer and customer acquisition cost. A final budget decision should also consider advertising expenditure, which was not available in this dataset.

## Approach:
- Loaded the CSV, JSON and Excel datasets using pandas.
- Investigated missing data, duplicate records, invalid references, inconsistent categories and invalid quantities.
- Cleaned and validated the datasets, documenting checks, decisions and row counts in the cleaning log.
- Calculated customer acquisition volume and revenue per customer for each channel.
- Calculated 90-day repeat purchase rates, excluding customers without a full 90-day follow-up period.
- Compared customer share, revenue share, revenue per customer and repeat purchase rates across acquisition channels.
- Produced 3 distinct charts to uncover findings.

## Repository structure:
| Folder/File | Contents |
|---|---:|
| notebooks/ | Main project analysis notebook |
| src/ | Reusable Python functions imported by the notebook |
| outputs/ | Charts and cleaned dataset
| data/raw/ | Original datasets downloaded the LMS; excluded from Git |
| docs/ | Data cleaning log |
| .gitignore | Excludes raw data, virtual environments and other Git files |

## How to Run:
1. Clone or download this repository
2. Open a terminal in the repository root.
3. Create and activate a virtual environment if not done so: **python -m venv .venv**
4. Install the required packages: **pip install -r requirements.txt**
5. Download the original datasets from the LMS and place them into data/raw/.
6. Open notebooks/project3_analysis.ipynb in Jupyter and then **Shift + Ctrl + P** then select **Jupyter Restart Kernel and Run all Cells**.

## Limitations:
- Customers whose first orders was after 2nd October 2025 were excluded from the 90-day repeat purchase calculation because they did not have a follow-up data after 31st December 2025.
- Revenue per customer does not measure profit or account for expenditure.
- Advertising spend and customer acquisition cost were unavailable, preventing a direct comparison of channel profitability.
- The data contained missing customer names, regions, emails, duplicate order-lines rows, negative quantities and orphan records. These issues and the cleaning decisions are documented in the cleaning log.
