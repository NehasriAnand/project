"""
=============================================================================
Project Title   : Sales Data Analysis using Python
Author          : Data Analytics Intern
Tools Used      : Python, Pandas, Matplotlib, Seaborn, NumPy
Description     : End-to-end data analytics pipeline including data cleaning,
                  exploratory data analysis (EDA), KPI calculation, and 
                  publication-quality visualization generation.
=============================================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configure plot styles for modern, clean aesthetics
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 13
plt.rcParams['axes.titleweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.labelweight'] = 'bold'
plt.rcParams['figure.dpi'] = 150

# Ensure directories exist
OUTPUT_DIR = "charts"
DATA_PATH = os.path.join("data", "sales_data.csv")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_and_clean_data(file_path: str) -> pd.DataFrame:
    """
    Loads raw sales dataset and performs standard data cleaning & feature engineering.
    """
    print("\n" + "="*60)
    print(" 1. LOADING & CLEANING SALES DATASET")
    print("="*60)
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dataset not found at {file_path}")
        
    df = pd.read_csv(file_path)
    print(f"[*] Raw Dataset Loaded: {df.shape[0]} rows, {df.shape[1]} columns.")
    
    # 1. Convert Date column to datetime
    df['Date'] = pd.to_datetime(df['Date'])
    
    # 2. Check and clean text columns
    text_cols = ['Product', 'Category', 'Region', 'PaymentMethod', 'CustomerSegment']
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
            
    # 3. Handle missing or null values (if any)
    null_counts = df.isnull().sum().sum()
    if null_counts > 0:
        print(f"[!] Imputing/Dropping {null_counts} null values...")
        df.dropna(inplace=True)
    else:
        print("[*] Data Quality Check Passed: 0 missing values found.")
        
    # 4. Feature Engineering: Compute Revenue Metrics & Date dimensions
    df['GrossSales'] = df['UnitsSold'] * df['UnitPrice']
    df['DiscountAmount'] = df['GrossSales'] * df['Discount']
    df['NetSales'] = df['GrossSales'] - df['DiscountAmount']
    
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['MonthName'] = df['Date'].dt.strftime('%b')
    df['MonthYear'] = df['Date'].dt.strftime('%Y-%m')
    df['Quarter'] = 'Q' + df['Date'].dt.quarter.astype(str)
    
    print("[*] Feature Engineering Complete: Added GrossSales, DiscountAmount, NetSales, Month, Quarter.")
    return df


def display_executive_kpis(df: pd.DataFrame):
    """
    Computes and displays high-level executive KPIs.
    """
    total_revenue = df['NetSales'].sum()
    total_units = df['UnitsSold'].sum()
    total_orders = df['OrderID'].nunique()
    avg_order_value = total_revenue / total_orders if total_orders else 0
    total_discount_given = df['DiscountAmount'].sum()
    top_selling_category = df.groupby('Category')['NetSales'].sum().idxmax()
    top_region = df.groupby('Region')['NetSales'].sum().idxmax()
    
    print("\n" + "="*60)
    print(" 2. EXECUTIVE BUSINESS SUMMARY & DESCRIPTIVE STATISTICS")
    print("="*60)
    print(f" [+] Total Net Revenue       : ${total_revenue:,.2f}")
    print(f" [+] Total Units Sold        : {total_units:,} units")
    print(f" [+] Total Completed Orders  : {total_orders:,} orders")
    print(f" [+] Average Order Value     : ${avg_order_value:,.2f}")
    print(f" [+] Total Discounts Given   : ${total_discount_given:,.2f} (avg {(total_discount_given/(total_revenue+total_discount_given)*100):.1f}%)")
    print(f" [+] Top Revenue Category    : {top_selling_category}")
    print(f" [+] Top Performing Region   : {top_region}")
    print("="*60)
    
    print("\n--- Numerical Descriptive Statistics Summary ---")
    desc = df[['UnitsSold', 'UnitPrice', 'Discount', 'GrossSales', 'NetSales']].describe()
    print(desc.round(2).to_string())
    print("\n")


def analyze_monthly_performance(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyzes monthly sales trend and volume.
    """
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    monthly = df.groupby(['Month', 'MonthName']).agg(
        TotalRevenue=('NetSales', 'sum'),
        TotalUnits=('UnitsSold', 'sum'),
        OrderCount=('OrderID', 'count')
    ).reset_index().sort_values('Month')
    
    monthly['MoM_Growth_%'] = monthly['TotalRevenue'].pct_change() * 100
    
    print("--- Monthly Revenue Breakdown ---")
    print(monthly[['MonthName', 'TotalRevenue', 'TotalUnits', 'MoM_Growth_%']].to_string(index=False))
    return monthly


def analyze_product_performance(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculates product and category level metrics.
    """
    product_summary = df.groupby(['Product', 'Category']).agg(
        Revenue=('NetSales', 'sum'),
        Units=('UnitsSold', 'sum'),
        AvgPrice=('UnitPrice', 'mean')
    ).reset_index().sort_values('Revenue', ascending=False)
    
    print("\n--- Top 5 Revenue-Generating Products ---")
    print(product_summary.head(5).to_string(index=False))
    return product_summary


def analyze_regional_performance(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculates regional revenue and customer segment performance.
    """
    regional = df.groupby('Region').agg(
        Revenue=('NetSales', 'sum'),
        UnitsSold=('UnitsSold', 'sum'),
        OrderCount=('OrderID', 'count')
    ).reset_index().sort_values('Revenue', ascending=False)
    
    regional['RevenueShare_%'] = (regional['Revenue'] / regional['Revenue'].sum()) * 100
    print("\n--- Regional Market Share ---")
    print(regional.to_string(index=False))
    return regional


# =============================================================================
# DATA VISUALIZATION FUNCTIONS (Matplotlib & Seaborn)
# =============================================================================

def plot_monthly_trend(monthly_df: pd.DataFrame):
    """
    Generates a dual-axis line and bar chart for monthly sales and unit volume.
    """
    fig, ax1 = plt.subplots(figsize=(10, 5))
    
    # Bar plot for Units Sold
    color_bar = '#3b82f6'
    bars = ax1.bar(monthly_df['MonthName'], monthly_df['TotalUnits'], color=color_bar, alpha=0.35, label='Units Sold', width=0.55)
    ax1.set_xlabel('Month', fontweight='bold', labelpad=10)
    ax1.set_ylabel('Units Sold', color='#1e3a8a', fontweight='bold')
    ax1.tick_params(axis='y', labelcolor='#1e3a8a')
    ax1.grid(False)
    
    # Line plot for Total Net Revenue
    ax2 = ax1.twinx()
    color_line = '#0f766e'
    line = ax2.plot(monthly_df['MonthName'], monthly_df['TotalRevenue'], color=color_line, marker='o', linewidth=2.5, markersize=7, label='Net Revenue ($)')
    ax2.set_ylabel('Total Revenue ($)', color=color_line, fontweight='bold')
    ax2.tick_params(axis='y', labelcolor=color_line)
    ax2.yaxis.set_major_formatter('${x:,.0f}')
    
    # Annotate peak month
    max_rev_idx = monthly_df['TotalRevenue'].idxmax()
    max_row = monthly_df.loc[max_rev_idx]
    ax2.annotate(f"Peak: ${max_row['TotalRevenue']:,.0f}",
                 xy=(max_row['MonthName'], max_row['TotalRevenue']),
                 xytext=(0, 15), textcoords='offset points',
                 ha='center', fontweight='bold', color='#b91c1c',
                 arrowprops=dict(arrowstyle='->', color='#b91c1c', lw=1.5))
    
    plt.title('Monthly Sales Revenue & Volume Trend (2023)', pad=15)
    plt.tight_layout()
    
    out_path = os.path.join(OUTPUT_DIR, "1_monthly_sales_trend.png")
    plt.savefig(out_path, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"[+] Saved: {out_path}")


def plot_top_products(product_df: pd.DataFrame):
    """
    Generates horizontal bar chart for top products ranked by total revenue.
    """
    top_10 = product_df.head(10).sort_values('Revenue', ascending=True)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = sns.color_palette("mako", len(top_10))
    bars = ax.barh(top_10['Product'], top_10['Revenue'], color=colors, edgecolor='none', height=0.65)
    
    # Add data value labels
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 400, bar.get_y() + bar.get_height()/2, f"${width:,.0f}",
                va='center', ha='left', fontsize=9, fontweight='bold', color='#334155')
        
    ax.set_xlabel('Total Revenue Generated ($)', fontweight='bold', labelpad=10)
    ax.set_title('Top 10 Performing Products by Net Revenue', pad=15)
    ax.xaxis.set_major_formatter('${x:,.0f}')
    ax.set_xlim(0, top_10['Revenue'].max() * 1.18)
    
    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "2_top_products_sales.png")
    plt.savefig(out_path, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"[+] Saved: {out_path}")


def plot_regional_breakdown(df: pd.DataFrame):
    """
    Generates grouped bar chart showing regional performance across categories.
    """
    pivot_data = df.pivot_table(index='Region', columns='Category', values='NetSales', aggfunc='sum', fill_value=0)
    
    fig, ax = plt.subplots(figsize=(11, 6))
    pivot_data.plot(kind='bar', ax=ax, colormap='viridis', width=0.8, edgecolor='white', linewidth=0.8)
    
    ax.set_title('Regional Net Revenue by Product Category', pad=15)
    ax.set_xlabel('Geographic Region', fontweight='bold', labelpad=10)
    ax.set_ylabel('Total Revenue ($)', fontweight='bold')
    ax.yaxis.set_major_formatter('${x:,.0f}')
    ax.tick_params(axis='x', rotation=0)
    ax.legend(title='Category', frameon=True, facecolor='white', framealpha=0.9)
    
    plt.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "3_regional_performance.png")
    plt.savefig(out_path, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"[+] Saved: {out_path}")


def plot_category_share(df: pd.DataFrame):
    """
    Generates modern donut chart showing category contribution percentage.
    """
    cat_data = df.groupby('Category')['NetSales'].sum().sort_values(ascending=False)
    
    fig, ax = plt.subplots(figsize=(7, 7))
    palette = ['#10b981', '#3b82f6', '#f59e0b', '#8b5cf6', '#ec4899']
    
    wedges, texts, autotexts = ax.pie(
        cat_data, 
        labels=cat_data.index,
        autopct='%1.1f%%',
        startangle=140,
        colors=palette[:len(cat_data)],
        pctdistance=0.75,
        textprops=dict(fontweight='bold'),
        wedgeprops=dict(width=0.45, edgecolor='white', linewidth=2)
    )
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(10)
        
    ax.set_title('Revenue Share by Product Category', pad=15)
    plt.tight_layout()
    
    out_path = os.path.join(OUTPUT_DIR, "4_category_revenue_share.png")
    plt.savefig(out_path, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"[+] Saved: {out_path}")


def plot_executive_dashboard(df: pd.DataFrame, monthly_df: pd.DataFrame):
    """
    Creates a unified 4-panel executive dashboard summarizing key insights.
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Executive Sales Performance Dashboard (2023)', fontsize=16, fontweight='bold', y=0.98)
    
    # 1. Top Left: Monthly Trend
    axes[0, 0].plot(monthly_df['MonthName'], monthly_df['TotalRevenue'], color='#0284c7', marker='o', linewidth=2)
    axes[0, 0].fill_between(monthly_df['MonthName'], monthly_df['TotalRevenue'], color='#0284c7', alpha=0.15)
    axes[0, 0].set_title('Monthly Revenue Trajectory')
    axes[0, 0].set_ylabel('Revenue ($)')
    axes[0, 0].yaxis.set_major_formatter('${x:,.0f}')
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # 2. Top Right: Customer Segments
    seg_sales = df.groupby('CustomerSegment')['NetSales'].sum()
    axes[0, 1].pie(seg_sales, labels=seg_sales.index, autopct='%1.1f%%', colors=['#4f46e5', '#06b6d4', '#f97316'],
                   wedgeprops=dict(width=0.5, edgecolor='white'))
    axes[0, 1].set_title('Revenue by Customer Segment')
    
    # 3. Bottom Left: Payment Method Volume
    pm_counts = df['PaymentMethod'].value_counts()
    sns.barplot(x=pm_counts.values, y=pm_counts.index, hue=pm_counts.index, ax=axes[1, 0], palette='Blues_r', legend=False)
    axes[1, 0].set_title('Transaction Volume by Payment Method')
    axes[1, 0].set_xlabel('Number of Transactions')
    
    # 4. Bottom Right: Regional Revenue Comparison
    reg_sales = df.groupby('Region')['NetSales'].sum().sort_values()
    axes[1, 1].bar(reg_sales.index, reg_sales.values, color=['#38bdf8', '#818cf8', '#a78bfa', '#f472b6'])
    axes[1, 1].set_title('Total Revenue by Geographic Region')
    axes[1, 1].set_ylabel('Revenue ($)')
    axes[1, 1].yaxis.set_major_formatter('${x:,.0f}')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    out_path = os.path.join(OUTPUT_DIR, "5_sales_summary_dashboard.png")
    plt.savefig(out_path, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"[+] Saved: {out_path}")


def main():
    """
    Main pipeline controller.
    """
    print("\n" + "#"*60)
    print("       STARTING SALES DATA ANALYSIS PIPELINE")
    print("#"*60)
    
    # 1. Load and clean data
    df = load_and_clean_data(DATA_PATH)
    
    # 2. Executive KPIs
    display_executive_kpis(df)
    
    # 3. Detailed Data Analysis
    monthly_df = analyze_monthly_performance(df)
    product_df = analyze_product_performance(df)
    regional_df = analyze_regional_performance(df)
    
    # 4. Generate Visualizations
    print("\n" + "="*60)
    print(" 3. GENERATING HIGH-RESOLUTION VISUALIZATIONS")
    print("="*60)
    plot_monthly_trend(monthly_df)
    plot_top_products(product_df)
    plot_regional_breakdown(df)
    plot_category_share(df)
    plot_executive_dashboard(df, monthly_df)
    
    print("\n" + "#"*60)
    print("       PIPELINE EXECUTION COMPLETED SUCCESSFULLY!")
    print(f"       Charts exported to: {os.path.abspath(OUTPUT_DIR)}")
    print("#"*60 + "\n")


if __name__ == "__main__":
    main()
