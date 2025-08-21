# Projects-Portfolio
A collection of my financial and data analysis projects, including a BI dashboard for a family business and various valuation models.
# Kanchit Tiwari - Financial & Data Analysis Portfolio

Hello! I'm an MBA graduate with a passion for using data to solve real-world financial problems. This repository contains some of the key projects I have worked on.

---

## 1. Featured Project: Business Intelligence Dashboard for a Small Enterprise

This project involved creating a full-stack BI solution for a family-owned business to provide the first-ever unified view of its financial performance.

### The Problem
The business's financial data was siloed across 69 different sheets in a single Excel workbook, making any kind of overall performance analysis impossible.

### My Solution
I developed a two-part solution to turn this messy data into actionable insights.

**Part 1: Data Consolidation (Python)**
I wrote a Python script using the pandas library to programmatically:
- Open the master Excel file.
- Loop through all 69 sheets.
- Extract the data from each sheet and add a 'ClientName' column.
- Combine everything into a single, clean master CSV file, ready for analysis.
*(The script for this process can be found in the `Family-Business-BI-Project` folder.)*

**Part 2: Analysis & Visualization (Power BI)**
I then connected the clean master CSV file to Power BI and built a one-page dashboard.

**(Here you can embed the image of your dashboard!)**
![Financial Overview Dashboard](https://i.imgur.com/b95e04.png)

The dashboard features:
- Key Performance Indicators (KPIs) for total debit, credit, and receivables.
- Charts identifying the top customers by revenue.
- A trendline showing cash flow over time.
- Interactive filters for drilling down by year, month, and customer.

### The Result
This project transformed a major data challenge into a clear, interactive tool that empowered the business owner to make faster, more informed decisions.

---

## 2. Other Projects
- **DCF & Valuation Models:** Developed comprehensive financial models in Excel to assess the intrinsic value of publicly listed companies.
- **Banking Risk Analysis:** Analyzed a loan portfolio dataset using SQL and BI tools to identify key drivers of default and inform risk mitigation strategies.
