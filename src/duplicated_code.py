
def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["positive"] = [x for x in sales if x > 0]
    result["negative"] = [x for x in sales if x < 0]
    result["zero"] = [x for x in sales if x == 0]
    result["sorted"] = sorted(sales)
    result["first"] = sales[0] if sales else None
    result["last"] = sales[-1] if sales else None
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["positive"] = [x for x in purchases if x > 0]
    result["negative"] = [x for x in purchases if x < 0]
    result["zero"] = [x for x in purchases if x == 0]
    result["sorted"] = sorted(purchases)
    result["first"] = purchases[0] if purchases else None
    result["last"] = purchases[-1] if purchases else None
    return result
