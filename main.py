from file_handler import read_sales_data
from validator import validate_and_filter
from data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)
from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data
)
from utils.report_generator import generate_sales_report
from datetime import datetime
import os


def parse_transactions(raw_lines):
    transactions = []
    for line in raw_lines:
        parts = line.split("|")
        try:
            transactions.append({
                "TransactionID": parts[0],
                "Date": parts[1],
                "ProductID": parts[2],
                "ProductName": parts[3],
                "Quantity": int(parts[4]),
                "UnitPrice": float(parts[5].replace(",", "")),
                "CustomerID": parts[6],
                "Region": parts[7]
            })
        except:
            continue
    return transactions


def main():
    try:
        print("=" * 35)
        print("SALES ANALYTICS SYSTEM")
        print("=" * 35)

        # 1. Read file
        print("\n[1/10] Reading sales data...")
        raw_lines = read_sales_data("data/sales_data.txt")
        print(f"✓ Successfully read {len(raw_lines)} transactions")

        # 2. Parse
        print("\n[2/10] Parsing and cleaning data...")
        transactions = parse_transactions(raw_lines)
        print(f"✓ Parsed {len(transactions)} records")

        # 3. Filter options
        print("\n[3/10] Filter Options Available:")
        regions = sorted(set(t["Region"] for t in transactions))
        amounts = [t["Quantity"] * t["UnitPrice"] for t in transactions]

        print("Regions:", ", ".join(regions))
        print(f"Amount Range: ₹{int(min(amounts))} - ₹{int(max(amounts))}")

        choice = input("Do you want to filter data? (y/n): ").strip().lower()

        region_filter = None
        min_amt = None
        max_amt = None

        if choice == "y":
            region_filter = input("Enter region (or press Enter to skip): ").strip() or None
            min_val = input("Enter minimum amount (or press Enter to skip): ").strip()
            max_val = input("Enter maximum amount (or press Enter to skip): ").strip()

            min_amt = float(min_val) if min_val else None
            max_amt = float(max_val) if max_val else None

        # 4. Validate
        print("\n[4/10] Validating transactions...")
        valid_transactions, invalid_count, summary = validate_and_filter(
            transactions, region_filter, min_amt, max_amt
        )
        print(f"✓ Valid: {summary['final_count']} | Invalid: {invalid_count}")

        # 5. Analysis
        print("\n[5/10] Analyzing sales data...")
        calculate_total_revenue(valid_transactions)
        region_wise_sales(valid_transactions)
        top_selling_products(valid_transactions)
        customer_analysis(valid_transactions)
        daily_sales_trend(valid_transactions)
        find_peak_sales_day(valid_transactions)
        low_performing_products(valid_transactions)
        print("✓ Analysis complete")

        # 6. Fetch API products
        print("\n[6/10] Fetching product data from API...")
        api_products = fetch_all_products()
        print(f"✓ Fetched {len(api_products)} products")

        # 7. Enrich
        print("\n[7/10] Enriching sales data...")
        mapping = create_product_mapping(api_products)
        enriched_transactions = enrich_sales_data(valid_transactions, mapping)
        print(f"✓ Enriched {len(enriched_transactions)}/{len(valid_transactions)} transactions")

        # 8. Save enriched file
        print("\n[8/10] Saving enriched data...")
        save_enriched_data(enriched_transactions)
        print("✓ Saved to: data/enriched_sales_data.txt")

        # 9. Generate report
        print("\n[9/10] Generating report...")
        os.makedirs("output", exist_ok=True)
        generate_sales_report(valid_transactions, enriched_transactions)
        print("✓ Report saved to: output/sales_report.txt")

        # 10. Done
        print("\n[10/10] Process Complete!")
        print("=" * 35)

    except Exception as e:
        print("\n❌ ERROR OCCURRED")
        print("Reason:", str(e))
        print("Please check your files and try again.")


if __name__ == "__main__":
    main()
