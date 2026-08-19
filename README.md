# 📊 Sales Data Analysis using Python

An end-to-end Data Analytics project demonstrating data cleaning, exploratory data analysis (EDA), key business metric computation, and high-impact visual dashboards using **Python**, **Pandas**, and **Matplotlib/Seaborn**.

---

## 📌 Project Overview & Objectives

In modern business environments, raw sales records contain critical answers to revenue growth, product demand, and regional expansion. This project analyzes transactional sales data across a full calendar year to uncover seasonal trends, top revenue drivers, geographic market performance, and consumer payment preferences.

### Key Objectives:
1. **Data Ingestion & Cleaning**: Handle missing values, parse date-time structures, remove anomalies, and create calculated financial metrics (`GrossSales`, `DiscountAmount`, `NetSales`).
2. **Exploratory Data Analysis (EDA)**: Calculate essential Key Performance Indicators (KPIs) such as Total Revenue, Total Volume, Average Order Value (AOV), and Month-over-Month (MoM) growth rates.
3. **Multi-Dimensional Segmentation**: Break down sales by **Category**, **Product**, **Region**, and **Customer Segment**.
4. **Data Visualization**: Generate 5 clear, high-resolution charts to communicate insights effectively to business stakeholders.
5. **Actionable Recommendations**: Translate data findings into strategic business advice.

---

## 🛠️ Tech Stack & Tools Used

| Tool / Library | Version | Purpose in this Project |
|---|---|---|
| **Python** | 3.10+ | Core programming language |
| **Pandas** | 2.0+ | Data manipulation, transformation, filtering, and aggregation |
| **NumPy** | 1.24+ | Vectorized numerical operations |
| **Matplotlib** | 3.7+ | Low-level plotting control, figure layouts, and chart exporting |
| **Seaborn** | 0.12+ | Statistical data visualization and color palette styling |

---

## 📁 Repository Structure

```
sales-data-analysis/
├── data/
│   └── sales_data.csv             # Raw sales transaction dataset (120+ records)
├── charts/                        # High-resolution generated charts
│   ├── 1_monthly_sales_trend.png  # Dual-axis monthly revenue & volume trend
│   ├── 2_top_products_sales.png   # Ranked horizontal bar chart of top products
│   ├── 3_regional_performance.png # Grouped bar chart: Region vs Category
│   ├── 4_category_revenue_share.png # Donut chart of category contribution %
│   └── 5_sales_summary_dashboard.png # 4-panel executive overview dashboard
├── sales_analysis.py              # Main automated Python analytics script
├── requirements.txt               # Required Python packages
├── INTERVIEW_GUIDE.md             # 60-second pitch, methodology & Viva Q&A
└── README.md                      # Comprehensive project documentation
```

---

## 📋 Dataset Schema & Data Dictionary

The dataset (`data/sales_data.csv`) captures granular order-level data:

| Column Name | Data Type | Description | Example Value |
|---|---|---|---|
| `OrderID` | String | Unique alphanumeric identifier for each order | `ORD-1001` |
| `Date` | Datetime | Transaction date (`YYYY-MM-DD`) | `2023-01-05` |
| `Product` | String | Specific product purchased | `Laptop`, `Smartphone` |
| `Category` | String | High-level product classification | `Electronics`, `Clothing` |
| `Region` | String | Sales territory (`North`, `South`, `East`, `West`) | `North` |
| `UnitsSold` | Integer | Quantity of units purchased | `3` |
| `UnitPrice` | Float | Price per individual unit ($) | `850.00` |
| `Discount` | Float | Discount percentage applied (0.00 to 0.20) | `0.10` (10%) |
| `PaymentMethod` | String | Payment channel used | `Credit Card`, `UPI` |
| `CustomerSegment`| String | Customer type (`Consumer`, `Corporate`, `Small Business`) | `Corporate` |

---

## ⚙️ Data Processing & Feature Engineering

During the pipeline execution in `sales_analysis.py`, several feature engineering transformations are performed:

$$\text{Gross Sales} = \text{UnitsSold} \times \text{UnitPrice}$$
$$\text{Discount Amount} = \text{Gross Sales} \times \text{Discount}$$
$$\text{Net Sales (Revenue)} = \text{Gross Sales} - \text{Discount Amount}$$
$$\text{Average Order Value (AOV)} = \frac{\sum \text{Net Sales}}{\text{Total Orders}}$$

Date features like `Month`, `MonthName` (Jan, Feb, ...), `MonthYear`, and `Quarter` (Q1, Q2, Q3, Q4) are extracted to enable time-series slicing.

---

## 📈 Visualizations & Business Insights

### 1. Monthly Revenue & Volume Trajectory (`1_monthly_sales_trend.png`)
* **Finding**: Sales exhibit steady performance throughout Q1–Q3, followed by an aggressive exponential spike in **Q4 (November–December)**. December represents the annual peak due to holiday/festive purchasing.
* **Metric**: December revenue exceeded average monthly revenue by over **65%**.

### 2. Top Revenue-Generating Products (`2_top_products_sales.png`)
* **Finding**: High-ticket tech items dominate total revenue. **Laptops** and **Smartphones** are the top two revenue drivers, followed by **Tablets** and **Air Purifiers**.
* **Volume vs. Value**: While accessories (e.g., Desk Lamps, Backpacks) have high unit volume, tech hardware accounts for the lion's share of monetary value.

### 3. Regional Market Performance (`3_regional_performance.png`)
* **Finding**: The **North** and **West** regions lead in overall sales revenue, driven primarily by strong corporate and consumer adoption of Electronics and Furniture.
* **Opportunity**: The **East** region shows strong clothing and accessories demand, suggesting potential for localized promotional bundling.

### 4. Category Contribution Share (`4_category_revenue_share.png`)
* **Finding**: **Electronics** accounts for **71.8%** of total business revenue ($88,179.75), making it the primary core revenue pillar, followed by Furniture (10.4%) and Home Appliances (8.9%).

### 5. Unified Executive Dashboard (`5_sales_summary_dashboard.png`)
* Consolidates Monthly Trends, Customer Segment Distribution, Payment Channel usage, and Regional breakdown in a clean 4-panel executive graphic.
* **Consumer Segment** represents **53.6%** of total revenue, followed by **Corporate** at **37.2%** which yields the highest average basket value.
* **UPI (38 orders) and Credit Cards (34 orders)** together account for over **60%** of all completed payment transactions.

---

## 💡 Strategic Business Recommendations

1. **Inventory Preparation for Q4 Surge**:
   * Scale inventory procurement for Electronics (Laptops, Smartwatches) by September to avoid stockouts during Q4 peak demand.
2. **High-Margin Bundling**:
   * Pair high-volume, low-margin accessories (Desk Lamps, Wireless Headphones) with premium electronics to boost Average Order Value (AOV).
3. **Regional Targeted Campaigns**:
   * Implement targeted digital marketing in East and South regions focused on Home Appliances and Apparel.
4. **Loyalty Program for Corporate Segment**:
   * Corporate orders show higher retention and basket size; introduce tiered B2B corporate credit and discount contracts.

---

## 🚀 How to Run the Project Locally

### Prerequisites
Make sure Python 3.8+ is installed on your system.

### Steps:
1. **Clone or Navigate to the project directory**:
   ```bash
   cd c:/Users/ELCOT/student
   ```

2. **Install Required Libraries**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Analysis Pipeline**:
   ```bash
   python sales_analysis.py
   ```

4. **View Outputs**:
   - Terminal prints executive KPIs and formatted statistical tables.
   - All 5 generated charts will be saved inside the `charts/` directory.

---

## 🎓 Internship & Interview Ready

This project is tailored for Data Analytics and Business Intelligence internship presentations. See [INTERVIEW_GUIDE.md](INTERVIEW_GUIDE.md) for the **60-Second Elevator Pitch**, **Technical Code Walkthrough**, and **Viva Q&A Prep**.
