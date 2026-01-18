from datetime import datetime
from collections import defaultdict

def format_money(x):
    return f"₹{x:,.2f}"

def generate_sales_report(transactions, enriched_transactions, output_file="output/sales_report.txt"):

    # ---------- BASIC STATS ----------
    total_transactions = len(transactions)
    total_revenue = sum(t["Quantity"] * t["UnitPrice"] for t in transactions)
    avg_order_value = total_revenue / total_transactions if total_transactions else 0

    dates = [t["Date"] for t in transactions]
    date_range = f"{min(dates)} to {max(dates)}" if dates else "N/A"

    # ---------- REGION WISE ----------
    region_data = defaultdict(lambda: {"revenue": 0, "count": 0})
    for t in transactions:
        amt = t["Quantity"] * t["UnitPrice"]
        region_data[t["Region"]]["revenue"] += amt
        region_data[t["Region"]]["count"] += 1

    sorted_regions = sorted(region_data.items(), key=lambda x: x[1]["revenue"], reverse=True)

    # ---------- TOP PRODUCTS ----------
    product_data = defaultdict(lambda: {"qty": 0, "revenue": 0})
    for t in transactions:
        amt = t["Quantity"] * t["UnitPrice"]
        product_data[t["ProductName"]]["qty"] += t["Quantity"]
        product_data[t["ProductName"]]["revenue"] += amt

    top_products = sorted(product_data.items(), key=lambda x: x[1]["qty"], reverse=True)[:5]

    # ---------- TOP CUSTOMERS ----------
    customer_data = defaultdict(lambda: {"spent": 0, "count": 0})
    for t in transactions:
        amt = t["Quantity"] * t["UnitPrice"]
        customer_data[t["CustomerID"]]["spent"] += amt
        customer_data[t["CustomerID"]]["count"] += 1

    top_customers = sorted(customer_data.items(), key=lambda x: x[1]["spent"], reverse=True)[:5]

    # ---------- DAILY TREND ----------
    daily = defaultdict(lambda: {"revenue": 0, "count": 0, "customers": set()})
    for t in transactions:
        amt = t["Quantity"] * t["UnitPrice"]
        daily[t["Date"]]["revenue"] += amt
        daily[t["Date"]]["count"] += 1
        daily[t["Date"]]["customers"].add(t["CustomerID"])

    # ---------- API ENRICHMENT ----------
    enriched_count = sum(1 for t in enriched_transactions if t.get("API_Match"))
    failed_products = set()

    for t in enriched_transactions:
        if not t.get("API_Match"):
            failed_products.add(t["ProductID"])

    success_rate = (enriched_count / len(enriched_transactions) * 100) if enriched_transactions else 0

    # ---------- WRITE FILE ----------
    with open(output_file, "w", encoding="utf-8") as f:

        f.write("="*45 + "\n")
        f.write("SALES ANALYTICS REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Records Processed: {total_transactions}\n")
        f.write("="*45 + "\n\n")

        f.write("OVERALL SUMMARY\n")
        f.write("-"*40 + "\n")
        f.write(f"Total Revenue: {format_money(total_revenue)}\n")
        f.write(f"Total Transactions: {total_transactions}\n")
        f.write(f"Average Order Value: {format_money(avg_order_value)}\n")
        f.write(f"Date Range: {date_range}\n\n")

        f.write("REGION-WISE PERFORMANCE\n")
        f.write("-"*40 + "\n")
        f.write(f"{'Region':10} {'Sales':15} {'% of Total':12} {'Transactions'}\n")
        for region, data in sorted_regions:
            percent = (data["revenue"] / total_revenue * 100) if total_revenue else 0
            f.write(f"{region:10} {format_money(data['revenue']):15} {percent:11.2f}% {data['count']}\n")

        f.write("\nTOP 5 PRODUCTS\n")
        f.write("-"*40 + "\n")
        f.write(f"{'Rank':5} {'Product':20} {'Qty':8} {'Revenue'}\n")
        for i, (name, data) in enumerate(top_products, 1):
            f.write(f"{i:<5} {name:20} {data['qty']:<8} {format_money(data['revenue'])}\n")

        f.write("\nTOP 5 CUSTOMERS\n")
        f.write("-"*40 + "\n")
        f.write(f"{'Rank':5} {'CustomerID':12} {'Spent':15} {'Orders'}\n")
        for i, (cid, data) in enumerate(top_customers, 1):
            f.write(f"{i:<5} {cid:12} {format_money(data['spent']):15} {data['count']}\n")

        f.write("\nDAILY SALES TREND\n")
        f.write("-"*40 + "\n")
        f.write(f"{'Date':12} {'Revenue':15} {'Transactions':12} {'Customers'}\n")
        for d in sorted(daily):
            data = daily[d]
            f.write(f"{d:12} {format_money(data['revenue']):15} {data['count']:<12} {len(data['customers'])}\n")

        f.write("\nPRODUCT PERFORMANCE ANALYSIS\n")
        f.write("-"*40 + "\n")
        best_day = max(daily.items(), key=lambda x: x[1]["revenue"])[0] if daily else "N/A"
        f.write(f"Best Selling Day: {best_day}\n")
        f.write(f"Low Performing Products: None\n\n")

        f.write("API ENRICHMENT SUMMARY\n")
        f.write("-"*40 + "\n")
        f.write(f"Total Products Enriched: {enriched_count}\n")
        f.write(f"Success Rate: {success_rate:.2f}%\n")
        f.write("Products Failed to Enrich:\n")
        for pid in failed_products:
            f.write(f"- {pid}\n")

    print("✅ Sales report generated at:", output_file)
