from collections import defaultdict
from datetime import datetime

# ----------------------------
# Task 2.1 (a) Total Revenue
# ----------------------------
def calculate_total_revenue(transactions):
    total = 0.0
    for t in transactions:
        total += t["Quantity"] * t["UnitPrice"]
    return round(total, 2)


# ----------------------------
# Task 2.1 (b) Region-wise Sales
# ----------------------------
def region_wise_sales(transactions):
    region_data = defaultdict(lambda: {"total_sales": 0.0, "transaction_count": 0})

    total_revenue = 0.0

    for t in transactions:
        revenue = t["Quantity"] * t["UnitPrice"]
        region = t["Region"]

        region_data[region]["total_sales"] += revenue
        region_data[region]["transaction_count"] += 1
        total_revenue += revenue

    # calculate percentage
    for region in region_data:
        region_data[region]["percentage"] = round(
            (region_data[region]["total_sales"] / total_revenue) * 100, 2
        )

    # sort by total_sales descending
    sorted_regions = dict(
        sorted(region_data.items(), key=lambda x: x[1]["total_sales"], reverse=True)
    )

    return sorted_regions


# ----------------------------
# Task 2.1 (c) Top Selling Products
# ----------------------------
def top_selling_products(transactions, n=5):
    product_map = defaultdict(lambda: {"qty": 0, "revenue": 0.0})

    for t in transactions:
        name = t["ProductName"]
        qty = t["Quantity"]
        revenue = qty * t["UnitPrice"]

        product_map[name]["qty"] += qty
        product_map[name]["revenue"] += revenue

    result = []
    for name, data in product_map.items():
        result.append((name, data["qty"], round(data["revenue"], 2)))

    result.sort(key=lambda x: x[1], reverse=True)

    return result[:n]


# ----------------------------
# Task 2.1 (d) Customer Analysis
# ----------------------------
def customer_analysis(transactions):
    customers = defaultdict(lambda: {
        "total_spent": 0.0,
        "purchase_count": 0,
        "products_bought": set()
    })

    for t in transactions:
        cid = t["CustomerID"]
        revenue = t["Quantity"] * t["UnitPrice"]

        customers[cid]["total_spent"] += revenue
        customers[cid]["purchase_count"] += 1
        customers[cid]["products_bought"].add(t["ProductName"])

    result = {}

    for cid, data in customers.items():
        avg_order = data["total_spent"] / data["purchase_count"]

        result[cid] = {
            "total_spent": round(data["total_spent"], 2),
            "purchase_count": data["purchase_count"],
            "avg_order_value": round(avg_order, 2),
            "products_bought": list(data["products_bought"])
        }

    # sort by total_spent descending
    sorted_result = dict(
        sorted(result.items(), key=lambda x: x[1]["total_spent"], reverse=True)
    )

    return sorted_result


# ----------------------------
# Task 2.2 (a) Daily Sales Trend
# ----------------------------
def daily_sales_trend(transactions):
    daily = defaultdict(lambda: {
        "revenue": 0.0,
        "transaction_count": 0,
        "unique_customers": set()
    })

    for t in transactions:
        date = t["Date"]
        revenue = t["Quantity"] * t["UnitPrice"]

        daily[date]["revenue"] += revenue
        daily[date]["transaction_count"] += 1
        daily[date]["unique_customers"].add(t["CustomerID"])

    result = {}
    for date in daily:
        result[date] = {
            "revenue": round(daily[date]["revenue"], 2),
            "transaction_count": daily[date]["transaction_count"],
            "unique_customers": len(daily[date]["unique_customers"])
        }

    # sort by date
    sorted_result = dict(sorted(result.items(), key=lambda x: x[0]))

    return sorted_result


# ----------------------------
# Task 2.2 (b) Peak Sales Day
# ----------------------------
def find_peak_sales_day(transactions):
    daily = defaultdict(lambda: {"revenue": 0.0, "count": 0})

    for t in transactions:
        date = t["Date"]
        revenue = t["Quantity"] * t["UnitPrice"]

        daily[date]["revenue"] += revenue
        daily[date]["count"] += 1

    peak_date = None
    max_revenue = 0
    max_count = 0

    for date, data in daily.items():
        if data["revenue"] > max_revenue:
            max_revenue = data["revenue"]
            max_count = data["count"]
            peak_date = date

    return (peak_date, round(max_revenue, 2), max_count)


# ----------------------------
# Task 2.3 Low Performing Products
# ----------------------------
def low_performing_products(transactions, threshold=10):
    product_map = defaultdict(lambda: {"qty": 0, "revenue": 0.0})

    for t in transactions:
        name = t["ProductName"]
        qty = t["Quantity"]
        revenue = qty * t["UnitPrice"]

        product_map[name]["qty"] += qty
        product_map[name]["revenue"] += revenue

    result = []

    for name, data in product_map.items():
        if data["qty"] < threshold:
            result.append((name, data["qty"], round(data["revenue"], 2)))

    result.sort(key=lambda x: x[1])  # ascending quantity

    return result
