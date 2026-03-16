# Customer-Segmentation-Analysis-using-Python-task-4

## Project Overview

This project focuses on customer segmentation based on tenure using the Telco Customer Churn dataset. The goal is to analyze how long customers stay with the company and how their tenure affects their monthly spending behavior.

The project applies data analysis and visualization techniques to identify valuable customer segments and support better business decision-making and retention strategies.

This task was completed as part of a Business Analysis Internship at Saiket Systems.

## Business Objective

### The main objective of this project is to:

Segment customers based on their tenure

Analyze customer distribution across tenure groups

Compare average monthly charges between different customer segments

Generate insights for business strategy and customer retention

Customer segmentation helps organizations understand customer value and spending patterns.

## Dataset Description

The analysis is based on the Telco Customer Churn Dataset.

### Key features used in the project:

Column	                     Description
tenure	                     Number of months the customer stayed with the company
monthlycharges	             Monthly billing amount
tenure_group	               Customer category based on tenure

Customers are categorized into three groups:

0–12 months → New customers

13–36 months → Medium-term customers

37+ months → Long-term customers

## Technologies Used

Python

Pandas

Matplotlib

Data Visualization

Jupyter / Python Scripts

## Project Structure
customer-segmentation-analysis/

│
├── data/
│   └── cleaned_telco_customer_churn.csv
│
├── scripts/
│   └── customer_segmentation.py
│
├── outputs/
│   ├── tenure_distribution_chart.png
│   └── monthly_charges_bar_chart.png
│
├── README.md
└── requirements.txt
## Methodology

### 1 Data Loading

The dataset is loaded using Pandas for analysis.

### 2 Customer Segmentation

Customers are grouped into categories based on their tenure.

### 3 Data Visualization

Two visualizations were created:

#### Donut Chart

Shows customer distribution by tenure group.

#### Bar Chart

Compares average monthly charges across tenure groups.

The charts clearly highlight differences in customer spending behavior.

## Key Insights

The analysis revealed several important insights:

Long-term customers (37+ months) represent the largest segment of the customer base.

Average monthly charges increase with customer tenure.

Long-term customers spend the most on average.

New customers typically subscribe to lower-cost plans.

For example, the average monthly charges increase from around 56 to 72 as tenure increases, showing a strong relationship between customer loyalty and revenue.

## Business Interpretation

The results indicate that long-term customers are the most valuable segment for the company.

Higher spending among these customers suggests:

Successful service upgrades

Effective customer retention

Increased plan adoption over time

Businesses can use these insights to:

Design loyalty programs

Offer personalized plans

Improve customer retention strategies.

## Conclusion

Customer segmentation based on tenure provides valuable insights into customer behavior and revenue trends. Visualizing these patterns helps businesses identify high-value customer segments and make data-driven strategic decisions.

This project demonstrates how data visualization can transform raw data into actionable business insights.

Author

Adeel Khan
Business Analysis Intern
Saiket Systems

