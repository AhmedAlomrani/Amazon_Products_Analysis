# Amazon Products Analysis

**Do bigger discounts mean better ratings?** I cleaned 1,465 Amazon product listings in Python and built a two-page Power BI report to find out.

**Short answer: no.** Products discounted by more than 75% average **3.99** stars, against **4.17** for those at 25% or less. The gap is small, so discount alone does not explain a rating.

![Overview page](images/overview.png)

![Discount vs Rating page](images/discount_vs_rating.png)

## Key findings

| Discount | Average rating | Products |
|---|---|---|
| 0-25% | 4.17 | 249 |
| 26-50% | 4.10 | 493 |
| 51-75% | 4.07 | 481 |
| 76-100% | 3.99 | 127 |

- **The link is weak.** The correlation between discount and rating is -0.16.
- **It depends on the category.** The drop is clearest in Home & Kitchen. In Computers & Accessories, the best average (4.21) is at 26-50% off.
- **About 75% of products are rated 4 stars or higher**, and most sit between 4.0 and 4.3.
- **Three categories hold 97% of the products:** Electronics, Home & Kitchen, and Computers & Accessories.

## What the data cannot say

- **This is not cause and effect.** A weak product may get both a low rating and a big discount. Testing it would mean changing the discount on the same product and comparing ratings before and after.
- **Total Reviews (24M) is overstated.** Colour and size variants of one product often show the same review count, so it is counted more than once.
- **Small groups are unreliable.** Five categories have only one or two products, and Home & Kitchen has 14 products above 75% off.

## Data cleaning

| Problem | Decision |
|---|---|
| Prices stored as text (`₹1,099`) | Removed the symbol and commas, kept decimals |
| Discount stored as text (`64%`) | Converted to `0.64` |
| One rating was `\|` | Dropped the row, the real value is unknown |
| 114 rows repeated a `product_id` | Kept the first of each |
| Two products had no review count | Dropped in the script (see note) |
| Category was one long path | Split into main and sub category |

**Note:** the script ends with 1,348 products. The report and `data/amazon_clean.csv` still include the two products with no review count, so they show **1,350**. The average ratings above are the same either way.

## Files

| File | What it is |
|---|---|
| `clean_data.py` | Cleaning script, split into cells for VS Code |
| `data/amazon_clean.csv` | Cleaned data used by the report |
| `dashboard/amazon_dashboard.pbix` | Power BI report |
| `dashboard/amazon_dashboard.pdf` | The report as a PDF |

## Run it

1. Download `amazon.csv` from the [Amazon Sales Dataset on Kaggle](https://www.kaggle.com/datasets/karkavelrajaj/amazon-sales-dataset) and put it next to `clean_data.py`. It is not included here because it contains reviewer names.
2. Run:
   ```bash
   pip install -r requirements.txt
   python clean_data.py
   ```
3. Open the `.pbix` file in Power BI Desktop. To refresh it, point the data source to your own copy of `amazon_clean.csv`.

## Tools

Python (pandas), Power BI (Power Query, DAX)

## Author

**Ahmed Alomrani**

- GitHub: [AhmedAlomrani](https://github.com/AhmedAlomrani)
- LinkedIn: [Ahmed Alomrani](https://www.linkedin.com/in/ahmed-alomrani-)
