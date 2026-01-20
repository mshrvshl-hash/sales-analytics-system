# Sales Analytics System

## Student Information
Name: Vishal Mishra 
Student ID: bitsom_ba_25071903  
Course: Python Programming  

---

## Project Overview

This project implements a Sales Data Analytics System using Python. The system reads messy sales transaction data from a text file, cleans and validates the data, performs sales analysis, and generates a comprehensive report for business decision-making.

---

## Folder Structure

sales-analytics-system/
│
├── main.py
├── README.md
├── requirements.txt
│
├── data/
│   └── sales_data.txt
│
├── output/
│   ├── cleaned_sales_data.txt
│   └── sales_report.txt
│
└── utils/
    ├── __init__.py
    ├── data_processor.py
    ├── file_handler.py
    └── api_handler.py

---

## Features Implemented

- Reads non-UTF8 encoded sales data file
- Cleans invalid records based on business rules
- Removes formatting issues in numbers and product names
- Prints validation statistics
- Saves cleaned data to output file
- Performs region-wise and product-wise sales analysis
- Identifies top 5 products by revenue
- Generates a formatted sales report

---

## How to Run the Project

1. Open terminal in project folder
2. Run:

```bash
python main.py

Check the output folder for:

cleaned_sales_data.txt

sales_report.txt

Sample Output

Total records parsed: 81
Invalid records removed: 11
Valid records after cleaning: 70

Learning Outcomes

File handling in Python

Data cleaning and validation

Dictionary-based aggregation

Modular programming using functions

Report generation

Challenges Faced

Handling import errors due to folder structure

Managing data quality issues in text file

Both were resolved using proper package structure and validation logic.

Conclusion

This project demonstrates a complete Python-based data analytics workflow from raw data ingestion to business reporting.


