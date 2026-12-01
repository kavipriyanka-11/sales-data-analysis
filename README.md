# 📊 Sales Data Analysis

A Python data analysis project that explores **10,000+ sales records** to identify **revenue trends by region,
product category and month**. The project covers the complete workflow: data cleaning, exploratory analysis and
six visualizations, all documented in a Jupyter Notebook.

**Tools:** Python · Pandas · NumPy · Matplotlib · Seaborn · Jupyter Notebook

---

## 🎯 Objectives

- Clean a messy sales dataset (duplicates, missing values, wrong data types)
- Calculate revenue and key business metrics
- Find top-performing regions, categories, products and months
- Present the findings with clear visualizations

---

## 📁 Project Structure

```
sales-data-analysis
├── data
│   └── sales_data.csv            # Raw dataset (10,500 rows, intentionally messy)
├── images                        # Charts exported by the notebook
├── generate_data.py              # Script that creates the dataset
├── sales_analysis.ipynb          # Main analysis notebook
├── requirements.txt
└── README.md
```

> **About the data:** `sales_data.csv` is a **synthetic dataset** created by `generate_data.py` (fixed random seed)
> so the project can be reproduced by anyone. To analyse your own data, replace the CSV with a file that has the same columns:
> `order_id, order_date, region, category, product, quantity, unit_price, discount`.

---

## 🧹 Data Cleaning

| Problem found                                      | How it was handled                                |
|----------------------------------------------------|---------------------------------------------------|
| 500 duplicate rows                                 | Removed exact duplicates (10,500 → 10,000 rows)   |
| `order_date` stored as text                        | Converted to datetime                             |
| `quantity` loaded as float because of missing data | Filled with the median and converted to integer   |
| Inconsistent spaces / casing in `region`           | Stripped whitespace and standardised casing       |
| Missing `region`                                   | Labelled as `Unknown`                             |
| Missing `discount`                                 | Assumed no discount (0)                           |
| Missing `unit_price`                               | Filled with the median price of the same product  |

After cleaning, the dataset has **no missing values**, and `revenue = quantity × unit_price × (1 − discount)` is added.

---

## 📈 Visualizations

| | |
|---|---|
| ![Monthly revenue trend](images/01_monthly_revenue_trend.png) | ![Revenue by region](images/02_revenue_by_region.png) |
| ![Revenue by category](images/03_revenue_by_category.png) | ![Top 10 products](images/04_top_10_products.png) |
| ![Region-category heatmap](images/05_region_category_heatmap.png) | ![Monthly revenue by category](images/06_monthly_revenue_by_category.png) |

---

## 🔍 Key Findings

- **Total revenue:** about **$1.58M** from **10,000 orders** (average order value ≈ **$158**).
- **Seasonality:** revenue peaks in **November ($191K)** and **December ($187K)**; February is the lowest month ($106K).
- **Top region:** **West** (≈ $409K), followed by **South** (≈ $384K). Central is the smallest region.
- **Top category:** **Home & Kitchen** (≈ $485K); with Electronics it generates more than half of all revenue.
- **Top products:** Smart Watch, Vacuum Cleaner and Cookware Set – high-priced items drive revenue even though low-priced
  products are ordered just as often.
- **Best region–category combinations:** Home & Kitchen in the **South** and **West** (≈ $125K each).

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/sales-data-analysis.git
cd sales-data-analysis

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) regenerate the dataset
python generate_data.py

# 5. Open the notebook
jupyter notebook sales_analysis.ipynb
```

Run all cells (**Kernel → Restart & Run All**). Charts are also saved to the `images/` folder.

---

## 🔮 Future Improvements

- Forecast monthly revenue using time-series models
- Customer segmentation and repeat-purchase analysis
- Interactive dashboard with Streamlit or Power BI

---

## 👩‍💻 Author

**Kavi Priyanka**
📧 kavipriyanka471@gmail.com
🔗 [LinkedIn](https://www.linkedin.com/in/kavi-priyanka11)
