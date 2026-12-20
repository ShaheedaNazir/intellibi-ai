import csv
import json
from kpi_engine import calculate_revenue, calculate_profit

products = []

with open("data/sales_data.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["units_sold"] = int(row["units_sold"])
        row["selling_price"] = float(row["selling_price"])
        row["expenses"] = float(row["expenses"])

        products.append(row)

total_revenue = 0
total_profit = 0
total_units_sold = 0

for product in products:
    revenue = calculate_revenue(
        product["units_sold"], product["selling_price"] 

    )
    profit = calculate_profit(revenue, product["expenses"]) 
    total_revenue += revenue
    total_profit += profit
    total_units_sold += product["units_sold"]

    print(f"product: {product['product_name']}")
    print(f"Revenue: EUR {revenue:.2f}")
    print(f"Profit: EUR {profit:.2f}")
    print("-" * 30)

print("\nBUSINESS PERFORMANCE SUMMARY")
print("-" * 40)
print(f"Total Revenue: EUR {total_revenue:,.2f}")
print(f"Total Profit: EUR {total_profit:,.2f}")
print(f"Total Units Sold: {total_units_sold}")

business_report = {
    "total_products": len(products),
    "total_revenue": total_revenue,
    "total_profit": total_profit,
    "total_units_sold": total_units_sold
}

with open("data/business_report.json", mode="w", encoding="utf-8") as file:
    json.dump(business_report, file, indent=4)

print("\nBusiness report exported successfully.")