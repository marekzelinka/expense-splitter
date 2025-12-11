from typing import NamedTuple

from format_currency import format_currency
from pyinputplus import inputFloat, inputInt


class CalculatorValues(NamedTuple):
    bill_amount: float
    tip: int
    people_count: int


def get_calculator_values() -> CalculatorValues:
    bill_amount = inputFloat("Bill: ", greaterThan=0)
    tip = inputInt("Tip (%): ", min=0) / 100
    people_count = inputInt("Number of people: ", min=1)

    return CalculatorValues(bill_amount, tip, people_count)


class CalculatorResults(NamedTuple):
    tip_per_person: float
    total_per_person: float
    total_bill: float


def calculate_tip(values: CalculatorValues) -> CalculatorResults:
    share_per_person = values.bill_amount / values.people_count
    tip_per_person = share_per_person * values.tip
    total_per_person = share_per_person + tip_per_person
    total_bill = total_per_person * values.people_count

    return CalculatorResults(tip_per_person, total_per_person, total_bill)


def print_tip_results(results: CalculatorResults) -> None:
    print("Results:")
    print(
        f"Tip amount: {format_currency(results.tip_per_person, currency_code='USD')}/person"
    )
    print(
        f"Total: {format_currency(results.total_per_person, currency_code='USD')}/person"
    )
    print(f"Total Bill: {format_currency(results.total_bill, currency_code='USD')}")


def main() -> None:
    values = get_calculator_values()
    results = calculate_tip(values)
    print_tip_results(results)


if __name__ == "__main__":
    main()
