from datetime import datetime

def generate_sales_report(transactions, enriched_transactions, output_file="output/sales_report.txt"):

    total_revenue = sum(t["Quantity"] * t["UnitPrice"] for t in transactions)
    total_transactions = len(transactions)
    avg_order = total_revenue / total_transactions if total_transactions else 0

    dates = [t["Date"] for t in transactions]
    date_range = f"{min(dates)} to {max(dates)}" if dates else "N/A"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("="*40 + "\n")
        f.write("SALES ANALYTICS REPORT\n")
        f.write(f"Generated: {datetime.now()}\n")
        f.write(f"Records Processed: {total_transactions}\n")
        f.write("="*40 + "\n\n")

        f.write("OVERALL SUMMARY\n")
        f.write("-"*40 + "\n")
        f.write(f"Total Revenue: ₹{total_revenue:,.2f}\n")
        f.write(f"Total Transactions: {total_transactions}\n")
        f.write(f"Average Order Value: ₹{avg_order:,.2f}\n")
        f.write(f"Date Range: {date_range}\n")

    print("Report saved to:", output_file)
