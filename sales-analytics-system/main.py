from utils.file_handler import read_sales_data
from utils.data_processor import (
    parse_transactions,
    validate_and_filter,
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

def main():
    try:
        print("=" * 40)
        print("SALES ANALYTICS SYSTEM")
        print("=" * 40)

        print("\n[1/10] Reading sales data...")
        raw_lines = read_sales_data("data/sales_data.txt")
        print(f"✓ Successfully read {len(raw_lines)} transactions")

        print("\n[2/10] Parsing and cleaning data...")
        transactions = parse_transactions(raw_lines)
        print(f"✓ Parsed {len(transactions)} records")

        print("\n[3/10] Filter Options Available:")
        regions = sorted(set(t["Region"] for t in transactions))
        amounts = [t["Quantity"] * t["UnitPrice"] for t in transactions]
        print("Regions:", ", ".join(regions))
        print(f"Amount Range: ₹{min(amounts):,.0f} - ₹{max(amounts):,.0f}")

        apply_filter = input("\nDo you want to filter data? (y/n): ").strip().lower()

        region = None
        min_amt = None
        max_amt = None

        if apply_filter == "y":
            region = input("Enter region: ").strip()
            min_amt = float(input("Enter minimum amount: "))
            max_amt = float(input("Enter maximum amount: "))

        print("\n[4/10] Validating transactions...")
        valid, invalid, summary = validate_and_filter(
            transactions,
            region=region,
            min_amount=min_amt,
            max_amount=max_amt
        )
        print(f"✓ Valid: {len(valid)} | Invalid: {len(invalid)}")

        print("\n[5/10] Analyzing sales data...")
        total_revenue = calculate_total_revenue(valid)
        region_stats = region_wise_sales(valid)
        top_products = top_selling_products(valid)
        customer_stats = customer_analysis(valid)
        daily_trend = daily_sales_trend(valid)
        peak_day = find_peak_sales_day(valid)
        low_products = low_performing_products(valid)
        print("✓ Analysis complete")

        print("\n[6/10] Fetching product data from API...")
        api_products = fetch_all_products()
        print(f"✓ Fetched {len(api_products)} products")

        print("\n[7/10] Enriching sales data...")
        mapping = create_product_mapping(api_products)
        enriched = enrich_sales_data(valid, mapping)
        success_count = sum(1 for t in enriched if t["API_Match"])
        print(f"✓ Enriched {success_count}/{len(enriched)} transactions")

        print("\n[8/10] Saving enriched data...")
        save_enriched_data(enriched)
        print("✓ Saved to: data/enriched_sales_data.txt")

        print("\n[9/10] Generating report...")
        generate_sales_report(valid, enriched)
        print("✓ Report saved to: output/sales_report.txt")

        print("\n[10/10] Process Complete!")
        print("=" * 40)

    except Exception as e:
        print("\n❌ ERROR OCCURRED")
        print("Reason:", str(e))
        print("Please check input files or code.")

if __name__ == "__main__":
    main()
