def calculate_denominations(balance_amount):
    # These are the denominations available in the shop from the PDF
    denominations = [500, 50, 20, 10, 5, 2, 1]
    result = {}
    remaining = int(balance_amount)
    
    for d in denominations:
        if remaining >= d:
            count = remaining // d
            result[d] = count
            remaining %= d
    return result