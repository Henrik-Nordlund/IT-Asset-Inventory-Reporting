# IT Asset Inventory Reporting

## Overview

This project demonstrates how Python can be used to retrieve, process and report IT asset data through an automated Excel reporting workflow.

The solution uses a SQLite database containing 50 randomly generated fictional IT assets as its data source. Python handles data retrieval, processing and validation, while **openpyxl** generates the Excel workbook.

The report provides a detailed asset inventory, key statistics, asset distribution by type and status, and warranty information.

The goal is to demonstrate practical Python scripting and automation for common IT administration and reporting tasks.

As in my xlwings project, I use Excel as the presentation layer because it is a very familiar tool for most people in any organization.

The focus of this project is on openpyxl, Excel automation and the use of Excel for reporting. However, data used in reporting often originates from technical sources, such as SIEM platforms or SQL databases. In this project, SQLite serves as the data source. The Python script used to create and populate the database is also included in this repository.

## Project Objectives

- Retrieve IT asset data from a SQL database.
- Validate and process the retrieved information.
- Generate an Excel workbook containing the asset inventory.
- Create a summary worksheet with key statistics.
- Apply conditional formatting to highlight asset status and expired warranties.
- Generate charts to visualize assets by type and status.
- Save the completed report automatically.

## Technologies

- **Python** – data processing and automation.
- **SQLite / SQL** – data storage and retrieval.
- **openpyxl** – Excel workbook generation, formatting and charts.

## Report Structure

The generated Excel workbook contains two worksheets:

| Worksheet | Description |
|---|---|
| Asset Inventory | Detailed inventory of all registered IT assets, including asset type, ownership, location, status and purchase information. |
| Summary | Key statistics, mobile device distribution by location, and charts showing assets by type and status. |

The report includes conditional formatting for asset status and expired warranties.

## Project Structure

```text
IT-Asset-Inventory-Reporting/
│
├── data/
│   └── asset_inventory.db
│
├── output/
│   └── IT Asset Inventory.xlsx
│
├── src/
│   ├── create_asset_database.py
│   └── generate_asset_report.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

The SQLite database and generated Excel report are created locally by the project scripts.

## Skills Demonstrated

- SQL data retrieval and SQLite database handling.
- Python scripting and data processing.
- Data validation and aggregation.
- Working with dictionaries and database records.
- Excel report generation using openpyxl.
- Conditional formatting and chart generation.
- File handling and workflow automation.

A sample Excel report is included in this repository.
