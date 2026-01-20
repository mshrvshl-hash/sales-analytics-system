#Q4 code
import requests

def fetch_all_products():
    """
    Fetches all products from DummyJSON API
    Returns: list of product dictionaries
    """
    url = "https://dummyjson.com/products?limit=100"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        print("API fetch successful.")
        return data.get("products", [])
    except Exception as e:
        print("API fetch failed:", e)
        return []

def create_product_mapping(api_products):
    """
    Creates mapping of product ID to product info
    """
    mapping = {}

    for p in api_products:
        mapping[p["id"]] = {
            "title": p.get("title"),
            "category": p.get("category"),
            "brand": p.get("brand"),
            "rating": p.get("rating")
        }

    return mapping

def enrich_sales_data(transactions, product_mapping):
    enriched = []

    for t in transactions:
        enriched_txn = t.copy()

        # Extract numeric product id from ProductID like P101 → 101
        try:
            api_id = int("".join(filter(str.isdigit, t["ProductID"])))
        except:
            api_id = None

        if api_id in product_mapping:
            api_data = product_mapping[api_id]
            enriched_txn["API_Category"] = api_data["category"]
            enriched_txn["API_Brand"] = api_data["brand"]
            enriched_txn["API_Rating"] = api_data["rating"]
            enriched_txn["API_Match"] = True
        else:
            enriched_txn["API_Category"] = None
            enriched_txn["API_Brand"] = None
            enriched_txn["API_Rating"] = None
            enriched_txn["API_Match"] = False

        enriched.append(enriched_txn)

    return enriched

def save_enriched_data(enriched_transactions, filename="data/enriched_sales_data.txt"):
    with open(filename, "w", encoding="utf-8") as f:

        header = "TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region|API_Category|API_Brand|API_Rating|API_Match"
        f.write(header + "\n")

        for t in enriched_transactions:
            line = "|".join([
                str(t.get("TransactionID")),
                str(t.get("Date")),
                str(t.get("ProductID")),
                str(t.get("ProductName")),
                str(t.get("Quantity")),
                str(t.get("UnitPrice")),
                str(t.get("CustomerID")),
                str(t.get("Region")),
                str(t.get("API_Category")),
                str(t.get("API_Brand")),
                str(t.get("API_Rating")),
                str(t.get("API_Match"))
            ])
            f.write(line + "\n")

    print(f"Enriched data saved to {filename}")
