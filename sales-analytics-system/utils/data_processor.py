#Q1 Code

def clean_sales_data(file_path):
    total_records = 0
    invalid_records = 0
    valid_records = 0

    cleaned_data = []

    with open(file_path, "r", encoding="latin-1") as file:
        header = file.readline()  # skip header

        for line in file:
            total_records += 1
            parts = line.strip().split("|")

            # If columns are not 8 → invalid
            if len(parts) != 8:
                invalid_records += 1
                continue

            transaction_id, date, product_id, product_name, quantity, unit_price, customer_id, region = parts

            # Remove invalid based on rules
            if not transaction_id.startswith("T"):
                invalid_records += 1
                continue

            if customer_id == "" or region == "":
                invalid_records += 1
                continue

            try:
                quantity = int(quantity.replace(",", ""))
                unit_price = float(unit_price.replace(",", ""))
            except:
                invalid_records += 1
                continue

            if quantity <= 0 or unit_price <= 0:
                invalid_records += 1
                continue

            # Clean commas in product name
            product_name = product_name.replace(",", "")

            cleaned_data.append([
                transaction_id, date, product_id,
                product_name, quantity, unit_price,
                customer_id, region
            ])

            valid_records += 1

    # Validation Output
    print("Total records parsed:", total_records)
    print("Invalid records removed:", invalid_records)
    print("Valid records after cleaning:", valid_records)

    return cleaned_data

def analyze_sales(cleaned_data):
    region_sales = {}
    product_sales = {}

    for row in cleaned_data:
        product_name = row[3]
        quantity = row[4]
        unit_price = row[5]
        region = row[7]

        revenue = quantity * unit_price

        # Region-wise sales
        if region not in region_sales:
            region_sales[region] = 0
        region_sales[region] += revenue

        # Product-wise sales
        if product_name not in product_sales:
            product_sales[product_name] = 0
        product_sales[product_name] += revenue

    return region_sales, product_sales

#Q2 Code
def parse_transactions(raw_lines):
    """
    Parses raw lines into clean list of dictionaries
    """

    transactions = []

    for line in raw_lines:
        parts = line.split("|")

        if len(parts) != 8:
            continue

        tid, date, pid, pname, qty, price, cid, region = parts

        # Clean commas
        pname = pname.replace(",", "")
        qty = qty.replace(",", "")
        price = price.replace(",", "")

        try:
            qty = int(qty)
        except:
            continue

        transaction = {
            "TransactionID": tid,
            "Date": date,
            "ProductID": pid,
            "ProductName": pname.replace(",", ""),
            "Quantity": qty,
            "UnitPrice": float(price),
            "CustomerID": cid,  # default if missing
            "Region": region
        }

        transactions.append(transaction)

    return transactions

def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    valid = []
    invalid_count = 0

    summary = {
        "total_input": len(transactions),
        "invalid": 0,
        "filtered_by_region": 0,
        "filtered_by_amount": 0,
        "final_count": 0
    }

    for t in transactions:
        try:
            if t["Quantity"] <= 0 or t["UnitPrice"] <= 0:
                raise Exception

            if not t["TransactionID"].startswith("T"):
                raise Exception

            if not t["ProductID"].startswith("P"):
                raise Exception

            if not t["CustomerID"].startswith("C"):
                raise Exception

            amount = t["Quantity"] * t["UnitPrice"]

            if region and t["Region"] != region:
                summary["filtered_by_region"] += 1
                continue

            if min_amount and amount < min_amount:
                summary["filtered_by_amount"] += 1
                continue

            if max_amount and amount > max_amount:
                summary["filtered_by_amount"] += 1
                continue

            valid.append(t)

        except:
            invalid_count += 1

    summary["invalid"] = invalid_count
    summary["final_count"] = len(valid)

    return valid, invalid_count, summary

#Q3 Code 2.1
def calculate_total_revenue(transactions):
    total = 0.0
    for t in transactions:
        total += t["Quantity"] * t["UnitPrice"]
    return round(total, 2)

def region_wise_sales(transactions):
    region_data = {}

    total_revenue = 0
    for t in transactions:
        total_revenue += t["Quantity"] * t["UnitPrice"]

    for t in transactions:
        region = t["Region"]
        revenue = t["Quantity"] * t["UnitPrice"]

        if region not in region_data:
            region_data[region] = {
                "total_sales": 0,
                "transaction_count": 0,
                "percentage": 0
            }

        region_data[region]["total_sales"] += revenue
        region_data[region]["transaction_count"] += 1

    for region in region_data:
        region_data[region]["percentage"] = round(
            (region_data[region]["total_sales"] / total_revenue) * 100, 2
        )

    return dict(
        sorted(region_data.items(), key=lambda x: x[1]["total_sales"], reverse=True)
    )
def top_selling_products(transactions, n=5):
    product_map = {}

    for t in transactions:
        name = t["ProductName"]
        qty = t["Quantity"]
        revenue = qty * t["UnitPrice"]

        if name not in product_map:
            product_map[name] = [0, 0]

        product_map[name][0] += qty
        product_map[name][1] += revenue

    result = []
    for name, vals in product_map.items():
        result.append((name, vals[0], round(vals[1], 2)))

    result.sort(key=lambda x: x[1], reverse=True)
    return result[:n]
def customer_analysis(transactions):
    customers = {}

    for t in transactions:
        cid = t["CustomerID"]
        amount = t["Quantity"] * t["UnitPrice"]

        if cid not in customers:
            customers[cid] = {
                "total_spent": 0,
                "purchase_count": 0,
                "products_bought": set()
            }

        customers[cid]["total_spent"] += amount
        customers[cid]["purchase_count"] += 1
        customers[cid]["products_bought"].add(t["ProductName"])

    for cid in customers:
        c = customers[cid]
        c["avg_order_value"] = round(c["total_spent"] / c["purchase_count"], 2)
        c["products_bought"] = list(c["products_bought"])

    return dict(
        sorted(customers.items(), key=lambda x: x[1]["total_spent"], reverse=True)
    )

#Q3 2.2
def daily_sales_trend(transactions):
    daily = {}

    for t in transactions:
        date = t["Date"]
        revenue = t["Quantity"] * t["UnitPrice"]
        customer = t["CustomerID"]

        if date not in daily:
            daily[date] = {
                "revenue": 0,
                "transaction_count": 0,
                "unique_customers": set()
            }

        daily[date]["revenue"] += revenue
        daily[date]["transaction_count"] += 1
        daily[date]["unique_customers"].add(customer)

def find_peak_sales_day(transactions):
    daily = daily_sales_trend(transactions)

    peak_date = None
    peak_revenue = 0
    peak_count = 0

    for date, data in daily.items():
        if data["revenue"] > peak_revenue:
            peak_revenue = data["revenue"]
            peak_count = data["transaction_count"]
            peak_date = date

    return (peak_date, round(peak_revenue, 2), peak_count)

#Q3 2.3
def low_performing_products(transactions, threshold=10):
    product_map = {}

    for t in transactions:
        name = t["ProductName"]
        qty = t["Quantity"]
        revenue = qty * t["UnitPrice"]

        if name not in product_map:
            product_map[name] = [0, 0]

        product_map[name][0] += qty
        product_map[name][1] += revenue

    result = []
    for name, vals in product_map.items():
        if vals[0] < threshold:
            result.append((name, vals[0], round(vals[1], 2)))

    result.sort(key=lambda x: x[1])
    return result

#Q5 Code
from datetime import datetime

def generate_sales_report(transactions, enriched_transactions, output_file="output/sales_report.txt"):
    total_revenue = sum(t["Quantity"] * t["UnitPrice"] for t in transactions)
    total_transactions = len(transactions)
    avg_order_value = total_revenue / total_transactions if total_transactions else 0

    dates = sorted(t["Date"] for t in transactions)
    date_range = f"{dates[0]} to {dates[-1]}" if dates else "N/A"

    # Region summary
    region_data = {}
    for t in transactions:
        region = t["Region"]
        amount = t["Quantity"] * t["UnitPrice"]
        region_data.setdefault(region, {"sales": 0, "count": 0})
        region_data[region]["sales"] += amount
        region_data[region]["count"] += 1

    # Top products
    product_data = {}
    for t in transactions:
        name = t["ProductName"]
        product_data.setdefault(name, {"qty": 0, "rev": 0})
        product_data[name]["qty"] += t["Quantity"]
        product_data[name]["rev"] += t["Quantity"] * t["UnitPrice"]

    top_products = sorted(product_data.items(), key=lambda x: x[1]["qty"], reverse=True)[:5]

    # Customers
    customer_data = {}
    for t in transactions:
        cid = t["CustomerID"]
        customer_data.setdefault(cid, {"spent": 0, "count": 0})
        customer_data[cid]["spent"] += t["Quantity"] * t["UnitPrice"]
        customer_data[cid]["count"] += 1

    top_customers = sorted(customer_data.items(), key=lambda x: x[1]["spent"], reverse=True)[:5]

    # Daily trend
    daily = {}
    for t in transactions:
        d = t["Date"]
        daily.setdefault(d, {"rev": 0, "count": 0, "cust": set()})
        daily[d]["rev"] += t["Quantity"] * t["UnitPrice"]
        daily[d]["count"] += 1
        daily[d]["cust"].add(t["CustomerID"])

    # API enrichment
    enriched = [t for t in enriched_transactions if t.get("API_Match")]
    failed = [t for t in enriched_transactions if not t.get("API_Match")]

    with open(output_file, "w", encoding="utf-8") as f:

        f.write("SALES ANALYTICS REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Records Processed: {total_transactions}\n")
        f.write("="*40 + "\n\n")

        f.write("OVERALL SUMMARY\n")
        f.write(f"Total Revenue: ₹{total_revenue:,.2f}\n")
        f.write(f"Total Transactions: {total_transactions}\n")
        f.write(f"Average Order Value: ₹{avg_order_value:,.2f}\n")
        f.write(f"Date Range: {date_range}\n\n")

        f.write("REGION-WISE PERFORMANCE\n")
        f.write("Region | Sales | % of Total | Transactions\n")
        for r,v in sorted(region_data.items(), key=lambda x: x[1]["sales"], reverse=True):
            pct = (v["sales"]/total_revenue)*100 if total_revenue else 0
            f.write(f"{r} | ₹{v['sales']:,.0f} | {pct:.2f}% | {v['count']}\n")
        f.write("\n")

        f.write("TOP 5 PRODUCTS\n")
        f.write("Rank | Product | Quantity | Revenue\n")
        for i,(p,v) in enumerate(top_products,1):
            f.write(f"{i} | {p} | {v['qty']} | ₹{v['rev']:,.2f}\n")
        f.write("\n")

        f.write("TOP 5 CUSTOMERS\n")
        f.write("Rank | CustomerID | Total Spent | Orders\n")
        for i,(c,v) in enumerate(top_customers,1):
            f.write(f"{i} | {c} | ₹{v['spent']:,.2f} | {v['count']}\n")
        f.write("\n")

        f.write("DAILY SALES TREND\n")
        f.write("Date | Revenue | Transactions | Unique Customers\n")
        for d in sorted(daily):
            f.write(f"{d} | ₹{daily[d]['rev']:,.2f} | {daily[d]['count']} | {len(daily[d]['cust'])}\n")
        f.write("\n")

        best_day = max(daily.items(), key=lambda x: x[1]["rev"])
        f.write("PRODUCT PERFORMANCE ANALYSIS\n")
        f.write(f"Best Selling Day: {best_day[0]} (₹{best_day[1]['rev']:,.2f})\n")

        f.write("\nAPI ENRICHMENT SUMMARY\n")
        f.write(f"Total Products Enriched: {len(enriched)}\n")
        rate = (len(enriched)/len(enriched_transactions))*100 if enriched_transactions else 0
        f.write(f"Success Rate: {rate:.2f}%\n")
        f.write("Products not enriched:\n")
        for t in failed:
            f.write(f"- {t['ProductName']}\n")

    print("Sales report generated at:", output_file)


