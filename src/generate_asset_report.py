import sqlite3
from pathlib import Path
from datetime import date
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import FormulaRule
from openpyxl.chart import BarChart, Reference

# Define database location
project_root = Path(__file__).resolve().parent.parent
database_path = project_root / "data" / "asset_inventory.db"
output_path = project_root / "output" / "IT Asset Inventory.xlsx"

# Connect to database
connection = sqlite3.connect(database_path)

# Return rows by column name
connection.row_factory = sqlite3.Row

# Retrieve asset inventory
cursor = connection.cursor()

cursor.execute("""
    SELECT *
    FROM assets
""")

assets = cursor.fetchall()

# Calculate summary statistics
total_assets = len(assets)

print(f"Total assets: {total_assets}")

# Calculate assets in use
assets_in_use = 0

for asset in assets:
    if asset["asset_status"] == "In use":
        assets_in_use += 1
print(f"assets in use: {assets_in_use}")

# Calculate assets under repair
assets_in_repair = 0

for asset in assets:
    if asset["asset_status"] == "Under repair":
        assets_in_repair += 1

# Calculate expired warranties
today = date.today()
expired_warranties = 0

for asset in assets:
    if asset["warranty_expiry"] is not None:
        warranty_date = date.fromisoformat(asset["warranty_expiry"])
        if warranty_date < today:
            expired_warranties += 1

# Calculate total purchase value
total_purchase_value = 0

for asset in assets:
    if asset["purchase_cost"] is not None:
        total_purchase_value += asset["purchase_cost"]

# Calculate legacy assets in use
legacy_assets_in_use = 0

for asset in assets:
    if asset["asset_status"] == "In use":
        if asset["purchase_date"] is not None:
            purchase_date = date.fromisoformat(asset["purchase_date"])
            if purchase_date < date(2022, 1, 1):
                legacy_assets_in_use += 1

# Count mobile devices in use by location
mobile_devices_by_location = {}

for asset in assets:
    if asset["asset_type"] == "Mobile device" and asset["asset_status"] == "In use":
        location = asset["location"]

        if location not in mobile_devices_by_location:
            mobile_devices_by_location[location] = 0

        mobile_devices_by_location[location] += 1

for location, count in mobile_devices_by_location.items():
    print(f"{location}: {count}")

# Count assets by type
assets_by_type = {}

for asset in assets:
    asset_type = asset["asset_type"]

    if asset_type not in assets_by_type:
        assets_by_type[asset_type] = 0

    assets_by_type[asset_type] += 1


# Count assets by status
assets_by_status = {}

for asset in assets:
    status = asset["asset_status"]

    if status not in assets_by_status:
        assets_by_status[status] = 0

    assets_by_status[status] += 1

# Error check starts here
# Check for missing values
fields_to_check = [
    "asset_name",
    "asset_type",
    "asset_status",
    "purchase_date",
    "warranty_expiry",
    "purchase_cost"
]

for field in fields_to_check:
    missing_values = 0

    for asset in assets:
        if asset[field] is None:
            missing_values += 1

    print(f"{field}: {missing_values} missing values")

    # Validate date formats
date_fields = ["purchase_date", "warranty_expiry"]

for field in date_fields:
    invalid_dates = 0

    for asset in assets:
        if asset[field] is not None:
            try:
                date.fromisoformat(asset[field])
            except ValueError:
                invalid_dates += 1

    print(f"{field}: {invalid_dates} invalid dates")

    # Validate asset status values
valid_statuses = ["In use", "Under repair", "In storage", "Retired"]

invalid_statuses = 0

for asset in assets:
    if asset["asset_status"] not in valid_statuses:
        invalid_statuses += 1
        print(f"Invalid status: {asset['asset_id']} - {asset['asset_status']}")

print(f"Invalid status values: {invalid_statuses}")

# Create Excel workbook
workbook = Workbook()

# Create worksheets
ws1 = workbook.active
ws1.title = "Asset Inventory"

ws2 = workbook.create_sheet("Summary")

# Define column headers
headers = [
    "Asset ID",
    "Asset Name",
    "Asset Type",
    "Manufacturer",
    "Model",
    "Assigned To",
    "Department",
    "Operating System",
    "Purchase Date",
    "Warranty Expiry",
    "Asset Status",
    "Location",
    "Purchase Cost"
]

# Write column headers
ws1.append(headers)

# Format header row
for cell in ws1[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(
        start_color="17365D",
        end_color="17365D",
        fill_type="solid"
    )
    cell.alignment = Alignment(horizontal="center")

# Save workbook# Populate asset inventory
for asset in assets:
    ws1.append([
        asset["asset_id"],
        asset["asset_name"],
        asset["asset_type"],
        asset["manufacturer"],
        asset["model"],
        asset["assigned_to"],
        asset["department"],
        asset["operating_system"],
        date.fromisoformat(asset["purchase_date"]),
        date.fromisoformat(asset["warranty_expiry"]),
        asset["asset_status"],
        asset["location"],
        asset["purchase_cost"]
    ])

# Adjust column widths
for column in ws1.columns:
    max_length = 0
    column_letter = get_column_letter(column[0].column)

    for cell in column:
        if cell.value is not None:
            max_length = max(max_length, len(str(cell.value)))

    ws1.column_dimensions[column_letter].width = max_length + 2

# Enable AutoFilter
ws1.auto_filter.ref = ws1.dimensions

# Freeze header row
ws1.freeze_panes = "A2"

# Format date columns
for row in range(2, ws1.max_row + 1):
    ws1.cell(row=row, column=9).number_format = "YYYY-MM-DD"
    ws1.cell(row=row, column=10).number_format = "YYYY-MM-DD"

# Format purchase costs
for row in range(2, ws1.max_row + 1):
    ws1.cell(row=row, column=13).number_format = '#,##0 "SEK"'

# Conditional formatting for asset status
ws1.conditional_formatting.add(
    f"K2:K{ws1.max_row}",
    FormulaRule(
        formula=['K2="In use"'],
        fill=PatternFill(
            start_color="C6EFCE",
            end_color="C6EFCE",
            fill_type="solid"
        )
    )
)

# Under repair - red
ws1.conditional_formatting.add(
    f"K2:K{ws1.max_row}",
    FormulaRule(
        formula=['K2="Under repair"'],
        fill=PatternFill(
            start_color="FFC7CE",
            end_color="FFC7CE",
            fill_type="solid"
        )
    )
)

# In storage - yellow
ws1.conditional_formatting.add(
    f"K2:K{ws1.max_row}",
    FormulaRule(
        formula=['K2="In storage"'],
        fill=PatternFill(
            start_color="FFEB9C",
            end_color="FFEB9C",
            fill_type="solid"
        )
    )
)

ws1.conditional_formatting.add(
    f"J2:J{ws1.max_row}",
    FormulaRule(
        formula=['AND(J2<>"",J2<TODAY())'],
        fill=PatternFill(
            start_color="FFC7CE",
            end_color="FFC7CE",
            fill_type="solid"
        )
    )
)

ws2["A1"] = "Total Assets"
ws2["B1"] = total_assets

ws2["A2"] = "Assets In Use"
ws2["B2"] = assets_in_use
ws2["A3"] = "Assets Under Repair"
ws2["B3"] = assets_in_repair

ws2["A4"] = "Expired Warranties"
ws2["B4"] = expired_warranties

ws2["A5"] = "Total Purchase Value (SEK)"
ws2["B5"] = total_purchase_value

ws2["A6"] = "Legacy Assets in Use (Purchased Before 2022)"
ws2["B6"] = legacy_assets_in_use

ws2["A8"] = "Mobile Devices in Use by Location"

ws2["A9"] = "Stockholm"
ws2["B9"] = mobile_devices_by_location.get("Stockholm", 0)

ws2["A10"] = "Gothenburg"
ws2["B10"] = mobile_devices_by_location.get("Gothenburg", 0)

ws2["A11"] = "Malmö"
ws2["B11"] = mobile_devices_by_location.get("Malmö", 0)

ws2["D1"] = "Asset Type"
ws2["E1"] = "Count"

for row, (asset_type, count) in enumerate(assets_by_type.items(), start=2):
    ws2.cell(row=row, column=4, value=asset_type)
    ws2.cell(row=row, column=5, value=count)

ws2["G1"] = "Asset Status"
ws2["H1"] = "Count"

for row, (status, count) in enumerate(assets_by_status.items(), start=2):
    ws2.cell(row=row, column=7, value=status)
    ws2.cell(row=row, column=8, value=count)

chart1 = BarChart()
chart1.title = "Assets by Type"
chart1.y_axis.title = "Number of Assets"
chart1.x_axis.title = "Asset Type"

data = Reference(ws2, min_col=5, min_row=1, max_row=7)
categories = Reference(ws2, min_col=4, min_row=2, max_row=7)

chart1.add_data(data, titles_from_data=True)
chart1.set_categories(categories)
chart1.x_axis.delete = False
chart1.y_axis.delete = False

ws2.add_chart(chart1, "J2")

chart2 = BarChart()
chart2.title = "Assets by Status"
chart2.y_axis.title = "Number of Assets"
chart2.x_axis.title = "Asset Status"

data = Reference(ws2, min_col=8, min_row=1, max_row=4)
categories = Reference(ws2, min_col=7, min_row=2, max_row=4)

chart2.add_data(data, titles_from_data=True)
chart2.set_categories(categories)
chart2.x_axis.delete = False
chart2.y_axis.delete = False

ws2.add_chart(chart2, "J20")

for column in ws2.columns:
    max_length = 0
    column_letter = get_column_letter(column[0].column)

    for cell in column:
        if cell.value is not None:
            max_length = max(max_length, len(str(cell.value)))

    ws2.column_dimensions[column_letter].width = max_length + 2

workbook.save(output_path)

print(f"Report saved to: {output_path}")

connection.close()