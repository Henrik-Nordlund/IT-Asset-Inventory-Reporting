# 01 – IT Asset Inventory Reporting

## Overview

This project demonstrates how Python can be used to retrieve, process and present IT asset data in an automated Excel report.

The solution uses a SQL database as its data source and **Python with openpyxl** to generate a structured Excel workbook containing an asset inventory, summary information and visual reporting.

The goal is to demonstrate practical scripting and automation for common IT administration and reporting tasks.

## Project Objectives

- Retrieve IT asset data from a SQL database.
- Validate and process the retrieved information.
- Generate an Excel workbook containing the asset inventory.
- Create a summary worksheet with key statistics.
- Apply conditional formatting to improve readability.
- Generate a chart to visualize the inventory data.
- Save the completed report automatically.

## Technologies

- **Python** – data processing and automation.
- **SQLite / SQL** – data storage and retrieval.
- **openpyxl** – Excel workbook generation and formatting.

## Report Structure

The generated Excel workbook will contain:

| Worksheet | Description |
|---|---|
| Asset Inventory | Detailed list of registered IT assets. |
| Summary | Aggregated information and key statistics. |

The report will also include conditional formatting and a chart to make the information easier to interpret.

## Project Structure

*Initial structure – to be updated during development.*

```text
01-IT-Asset-Inventory-Reporting/
│
├── data/
│   └── asset_inventory.db
│
├── output/
│   └── asset_inventory_report.xlsx
│
├── src/
│   └── main.py
│
├── requirements.txt
└── README.md
```

## Skills Demonstrated

- SQL data retrieval.
- Python scripting and data processing.
- Data validation.
- Excel report generation with openpyxl.
- Spreadsheet formatting and visualization.
- Basic workflow automation.

## Project Status

<em>In development.</em>

The project will be updated with implementation details and a sample report when completed.
