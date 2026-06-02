 # Customer Shopping Behavior Analysis

## Overview

This project focuses on analyzing customer shopping behavior using Python, MySQL, and Power BI. The objective is to identify customer purchasing patterns, spending behavior, product preferences, and subscription trends to support data-driven business decisions.

The project follows a complete analytics workflow including data cleaning, exploratory data analysis (EDA), SQL-based business analysis, dashboard development, reporting, and presentation creation.

---

## Dataset

**Dataset Name:** Customer Shopping Behavior Dataset

### Dataset Information

* Total Records: 3,900
* Total Features: 18
* Customer Demographics:

  * Age
  * Gender
  * Location
  * Subscription Status
* Purchase Information:

  * Product Category
  * Item Purchased
  * Purchase Amount
  * Season
  * Size
  * Color
* Customer Behavior:

  * Discount Applied
  * Previous Purchases
  * Purchase Frequency
  * Review Rating
  * Shipping Type

---

## Tools & Technologies

| Tool                 | Purpose                   |
| -------------------- | ------------------------- |
| Python               | Data Cleaning & EDA       |
| Pandas               | Data Manipulation         |
| MySQL                | Business Analysis Queries |
| Power BI             | Interactive Dashboard     |
| Microsoft PowerPoint | Project Presentation      |
| Gamma AI             | PPT Design & Storytelling |

---

## Project Workflow

### 1. Data Loading

* Imported dataset using Pandas
* Inspected structure and data types
* Generated summary statistics

### 2. Data Cleaning

* Identified missing values
* Handled missing review ratings
* Standardized column names
* Removed redundant fields
* Checked data consistency

### 3. Exploratory Data Analysis (EDA)

* Customer demographics analysis
* Spending behavior analysis
* Category-wise sales analysis
* Subscription trend analysis
* Rating and review analysis
* Discount usage analysis

### 4. SQL Analysis (MySQL)

Business questions answered:

1. Revenue by Gender
2. High-Spending Discount Users
3. Top Rated Products
4. Shipping Type Comparison
5. Subscribers vs Non-Subscribers Analysis
6. Discount-Dependent Products
7. Customer Segmentation
8. Top Products by Category
9. Repeat Buyers & Subscription Relationship
10. Revenue Contribution by Age Group

### 5. Power BI Dashboard Development

Created an interactive dashboard containing:

* Total Revenue KPI
* Customer Count
* Average Purchase Amount
* Revenue by Gender
* Revenue by Age Group
* Category Performance
* Subscription Analysis
* Shipping Type Analysis
* Customer Segmentation
* Product Performance

Interactive filters and slicers were added for better user experience.

### 6. Reporting

Prepared a detailed business report including:

* Key Findings
* Customer Insights
* Revenue Trends
* Product Performance
* Subscription Behavior
* Business Recommendations

### 7. Presentation (Gamma AI)

Created a professional presentation covering:

* Problem Statement
* Dataset Overview
* Methodology
* Analysis Process
* Dashboard Screenshots
* Key Insights
* Recommendations
* Conclusion

---

## Dashboard Highlights

### Key Metrics

* Total Revenue
* Total Customers
* Average Purchase Amount
* Subscription Percentage

### Visualizations

* Revenue by Gender
* Revenue by Age Group
* Category Sales Distribution
* Customer Segmentation
* Shipping Type Analysis
* Top Products
* Subscription Trends

---

## Results & Insights

### Key Findings

* Subscribers generated higher overall revenue.
* Loyal customers contributed significantly to sales.
* Certain products showed strong dependency on discounts.
* Age groups displayed different spending patterns.
* Top-rated products were not always the highest-selling products.
* Express shipping users tended to have higher purchase values.

### Business Recommendations

* Increase subscription benefits to improve retention.
* Implement loyalty programs for repeat buyers.
* Optimize discount strategies to protect profit margins.
* Promote highly rated products in marketing campaigns.
* Target high-value customer segments with personalized offers.

---

## How to Run

### Step 1: Clone Repository

```bash
git clone <repository-link>
cd customer-shopping-behavior-analysis
```

### Step 2: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn sqlalchemy pymysql
```

### Step 3: Run Python Analysis

```bash
python analysis.py
```

### Step 4: Load Data into MySQL

* Create database in MySQL.
* Import cleaned dataset.
* Execute SQL scripts available in `/sql_queries`.

### Step 5: Open Power BI Dashboard

* Open `.pbix` file in Power BI Desktop.
* Refresh data source if required.

### Step 6: View Report & Presentation

* Open project report PDF.
* Review Gamma AI presentation slides.

---

## Project Outcome

This project demonstrates end-to-end Data Analytics skills including:

* Data Cleaning
* Exploratory Data Analysis (EDA)
* SQL Query Writing
* Database Integration
* Business Analysis
* Dashboard Development
* Reporting
* Data Storytelling

