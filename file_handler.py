def read_sales_data(filename):
    """
    Reads sales data from file handling encoding issues
    Returns: list of raw lines (strings) without header and empty lines
    """

    encodings = ["utf-8", "latin-1", "cp1252"]

    for enc in encodings:
        try:
            with open(filename, "r", encoding=enc) as f:
                lines = f.readlines()

            # remove header
            lines = lines[1:]

            # remove empty lines
            clean_lines = [line.strip() for line in lines if line.strip()]

            return clean_lines

        except UnicodeDecodeError:
            continue

        except FileNotFoundError:
            print(f"Error: File not found -> {filename}")
            return []

    print("Error: Unable to read file with supported encodings.")
    return []


def parse_transactions(lines):
    """
    Converts raw CSV lines into list of transaction dictionaries
    """

    transactions = []

    for line in lines:
        parts = line.split(",")

        try:
            transaction = {
                "TransactionID": parts[0],
                "Date": parts[1],
                "ProductID": parts[2],
                "ProductName": parts[3],
                "Quantity": int(parts[4]),
                "UnitPrice": float(parts[5]),
                "CustomerID": parts[6],
                "Region": parts[7]
            }

            transactions.append(transaction)

        except Exception:
            # skip invalid/broken rows safely
            continue

    return transactions
