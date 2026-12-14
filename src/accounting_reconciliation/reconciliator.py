from decimal import Decimal

# Largest difference between allocations and the statement total treated as rounding.
BALANCE_TOLERANCE = Decimal("0.01")

def get_payments_total(payments):
    calculated_total_payments = Decimal("0.00")
    for payment in payments:
        calculated_total_payments += Decimal(str(payment[6]))
    print(f"Payments total: {calculated_total_payments}")
    return calculated_total_payments

def get_refunds_total(refunds):
    calculated_total_refunds = Decimal("0.00")
    for refund in refunds:
        calculated_total_refunds += Decimal(str(refund[6]))
    print(f"Refunds total: {calculated_total_refunds}")
    return calculated_total_refunds

def get_statement_total(statement):
    current_total = Decimal(str(statement[5]))
    print(f"Actual statement total: {current_total}")
    return current_total

def get_allocation_totals(payments, refunds, actual_fee):
    calculated_total_revenue = Decimal("0.00")
    calculated_total_liabilities = Decimal("0.00")

    for payment in payments:
        calculated_total_revenue += Decimal(
            str(get_allocation(payment[2])[0])
        )
        calculated_total_liabilities += Decimal(
            str(get_allocation(payment[2])[1])
        )

    for refund in refunds:
        calculated_total_revenue -= Decimal(
            str(get_allocation(refund[2])[0])
        )
        calculated_total_liabilities -= Decimal(
            str(get_allocation(refund[2])[1])
        )

    calculated_total_revenue += actual_fee

    return (calculated_total_revenue, calculated_total_liabilities)

def check_allocation_balance(statement_total, allocation_totals):
    """Compare revenue + liability against the statement total.

    Returns (difference, is_balanced). A difference beyond BALANCE_TOLERANCE
    means the allocations don't account for the statement's money.
    """
    allocated_total = allocation_totals[0] + allocation_totals[1]
    difference = allocated_total - Decimal(str(statement_total))
    is_balanced = abs(difference) <= BALANCE_TOLERANCE
    print(f"Allocated total: {allocated_total}")
    print(f"Allocation difference: {difference}")
    return (difference, is_balanced)


def get_allocation(activity, multiplier=1):
    district_revenue = (
        75 if activity == "District Issued Certificate"
        else 30 if activity == "Late Fee"
        else 20 if activity == "District Certificate ONLY: Reprint or Name Change"
        else 45
    )

    state_liability = (
        0 if activity in (
            "District Issued Certificate",
            "Late Fee",
            "District Certificate ONLY: Reprint or Name Change",
        )
        else 30
    )
    return (
        district_revenue * multiplier,
        state_liability * multiplier,
    )

def fee_adjustor(statement, calculated_total_payments, calculated_total_refunds):
    current_fee = Decimal(str(statement[4]))
    current_total = get_statement_total(statement)
    calculated_statement_total = ((calculated_total_payments - calculated_total_refunds) + current_fee)
    
    print(f"calculated statement total: {calculated_statement_total}")
    
    total_diff = Decimal(str(calculated_statement_total - current_total))
    
    print(f"Total difference: {total_diff}")
    print(f"Current fee: {current_fee}")
    if total_diff == Decimal("0.01"):
        current_fee -= Decimal("0.01")
        print(f"Actual fee: {current_fee}")
    elif total_diff == Decimal("-0.01"):
        current_fee += Decimal("0.01")
        print(f"Actual fee: {current_fee}")

    return current_fee