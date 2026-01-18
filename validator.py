def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    valid_transactions = []
    invalid_count = 0

    for t in transactions:
        try:
            if (
                t["Quantity"] <= 0 or
                t["UnitPrice"] <= 0 or
                not t["TransactionID"].startswith("T") or
                not t["ProductID"].startswith("P") or
                not t["CustomerID"].startswith("C")
            ):
                invalid_count += 1
                continue

            valid_transactions.append(t)

        except:
            invalid_count += 1

    filtered = valid_transactions.copy()

    filtered_by_region = 0
    filtered_by_amount = 0

    if region:
        before = len(filtered)
        filtered = [t for t in filtered if t["Region"] == region]
        filtered_by_region = before - len(filtered)

    if min_amount is not None or max_amount is not None:
        before = len(filtered)
        result = []

        for t in filtered:
            amount = t["Quantity"] * t["UnitPrice"]

            if min_amount is not None and amount < min_amount:
                continue
            if max_amount is not None and amount > max_amount:
                continue

            result.append(t)

        filtered = result
        filtered_by_amount = before - len(filtered)

    summary = {
        "total_input": len(transactions),
        "invalid": invalid_count,
        "filtered_by_region": filtered_by_region,
        "filtered_by_amount": filtered_by_amount,
        "final_count": len(filtered)
    }

    return filtered, invalid_count, summary
