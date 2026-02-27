import pandas as pd


def price_storage_contract_multi(
    injection_dates,
    withdrawal_dates,
    quantity_per_injection,
    quantity_per_withdrawal,
    injection_rate,
    withdrawal_rate,
    max_storage,
    storage_cost_per_month,
    price_function
):
    injection_dates = sorted(pd.to_datetime(injection_dates))
    withdrawal_dates = sorted(pd.to_datetime(withdrawal_dates))

    inventory = 0
    total_value = 0

    all_dates = sorted(injection_dates + withdrawal_dates)
    last_date = all_dates[0]

    for current_date in all_dates:

        months_passed = (
            (current_date.year - last_date.year) * 12
            + (current_date.month - last_date.month)
        )

        total_value -= months_passed * storage_cost_per_month
        last_date = current_date

        if current_date in injection_dates:
            inject_qty = min(quantity_per_injection, injection_rate)

            if inventory + inject_qty > max_storage:
                raise ValueError("Storage capacity exceeded")

            price = price_function(current_date)
            total_value -= price * inject_qty
            inventory += inject_qty

        if current_date in withdrawal_dates:
            withdraw_qty = min(quantity_per_withdrawal, withdrawal_rate)

            if withdraw_qty > inventory:
                raise ValueError("Not enough inventory to withdraw")

            price = price_function(current_date)
            total_value += price * withdraw_qty
            inventory -= withdraw_qty

    return total_value