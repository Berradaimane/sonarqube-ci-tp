
def summarize(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["positive"] = [x for x in values if x > 0]
    result["negative"] = [x for x in values if x < 0]
    result["zero"] = [x for x in values if x == 0]
    result["sorted"] = sorted(values)
    result["first"] = values[0] if values else None
    result["last"] = values[-1] if values else None

    return result


def summarize_sales(sales):
    return summarize(sales)


def summarize_purchases(purchases):
    return summarize(purchases)
