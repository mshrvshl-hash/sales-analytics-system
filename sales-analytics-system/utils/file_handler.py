
# Q1 code

def save_cleaned_data(cleaned_data, output_path):
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region\n")

        for row in cleaned_data:
            line = "|".join(str(x) for x in row)
            file.write(line + "\n")

    print("Cleaned data saved to:", output_path)

def generate_report(region_sales, product_sales, top_products, output_path):
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("SALES ANALYTICS REPORT\n")
        file.write("=====================\n\n")

        file.write("Region Wise Sales:\n")
        for region, revenue in region_sales.items():
            file.write(f"{region}: {round(revenue,2)}\n")

        file.write("\nProduct Wise Sales:\n")
        for product, revenue in product_sales.items():
            file.write(f"{product}: {round(revenue,2)}\n")

        file.write("\nTop 5 Products by Revenue:\n")
        for product, revenue in top_products:
            file.write(f"{product}: {round(revenue,2)}\n")

    print("Sales report generated at:", output_path)

#Q2 Code
def read_sales_data(filename):
    """
    Reads sales data from file handling encoding issues.
    Returns: list of raw lines (strings)
    """

    encodings = ["utf-8", "latin-1", "cp1252"]

    for enc in encodings:
        try:
            with open(filename, "r", encoding=enc) as file:
                lines = file.readlines()

                # Remove header and empty lines
                data_lines = []
                for line in lines[1:]:
                    line = line.strip()
                    if line != "":
                        data_lines.append(line)

                return data_lines

        except FileNotFoundError:
            print("Error: File not found ->", filename)
            return []

        except:
            continue

    print("Error: Unable to read file with supported encodings.")
    return []
