import requests
import os

BASE_URL = "https://dummyjson.com/products"


# -------------------------------------------------
# Task 3.1 (a) Fetch all products
# -------------------------------------------------
def fetch_all_products():
    """
    Fetches all products from DummyJSON API
    Returns: list of product dictionaries
    """
    try:
        url = f"{BASE_URL}?limit=100"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        products = data.get("products", [])

        print("✅ Products fetched successfully:", len(products))
        return products

    except Exception as e:
        print("❌ Failed to fetch products:", e)
        return []


# -------------------------------------------------
# Task 3.1 (b) Create product mapping
# -------------------------------------------------
def create_product_mapping(api_products):
    """
    Creates mapping of product_id -> product info
    """

    mapping = {}

    for p in api_products:
        pid = p.get("id")

        mapping[pid] = {
            "title": p.get("title"),
            "category": p.get("category"),
            "brand": p.get("brand"),
            "rating": p.get("rating"),
        }

    return mapping


# -------------------------------------------------
# Task 3.2 Enrich sales data
# -------------------------------------------------
def enrich_sales_data(transactions, product_mapping):
    enriched = []

    for t in transactions:
        new_t = t.copy()

        try:
            # extract numeric product id: P101 -> 101
            product_id_str = t.get("ProductID", "")
            numeric_id = int("".join(filter(str.isdigit, product_id_str)))

            if numeric_id in product_mapping:
                api_data = product_mapping[numeric_id]

                new_t["API_Category"] = api_data.get("category")
                new_t["API_Brand"] = api_data.get("brand")
                new_t["API_Rating"] = api_data.get("rating")
                new_t["API_Match"] = True
            else:
                new_t["API_Category"] = None
                new_t["API_Brand"] = None
                new_t["API_Rating"] = None
                new_t["API_Match"] = False

        except Exception:
            new_t["API_Category"] = None
            new_t["API_Brand"] = None
            new_t["API_Rating"] = None
            new_t["API_Match"] = False

        enriched.append(new_t)

    return enriched


# -------------------------------------------------
# Helper: Save enriched data to file
# -------------------------------------------------
def save_enriched_data(enriched_transactions, filename="data/enriched_sales_data.txt"):

    os.makedirs(os.path.dirname(filename), exist_ok=True)

    headers = [
        "TransactionID", "Date", "ProductID", "ProductName", "Quantity",
        "UnitPrice", "CustomerID", "Region",
        "API_Category", "API_Brand", "API_Rating", "API_Match"
    ]

    with open(filename, "w", encoding="utf-8") as f:
        f.write("|".join(headers) + "\n")

        for t in enriched_transactions:
            row = []
            for h in headers:
                val = t.get(h)
                if val is None:
                    val = ""
                row.append(str(val))

            f.write("|".join(row) + "\n")

    print("✅ Enriched data saved to:", filename)
