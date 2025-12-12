from typing import Annotated, NamedTuple

import typer
from format_currency import format_currency

app = typer.Typer()


class CalculatorResults(NamedTuple):
    tip_per_person: float
    total_per_person: float
    total_bill: float


def calculate_tip(bill: float, tip: int, people: int) -> CalculatorResults:
    share_per_person = bill / people
    tip_per_person = share_per_person * tip
    total_per_person = share_per_person + tip_per_person
    total_bill = total_per_person * people

    return CalculatorResults(tip_per_person, total_per_person, total_bill)


def print_tip_results(results: CalculatorResults) -> None:
    print(
        f"Tip amount: {format_currency(results.tip_per_person, currency_code='USD')}/person"
    )
    print(
        f"Total: {format_currency(results.total_per_person, currency_code='USD')}/person"
    )
    print(f"Total Bill: {format_currency(results.total_bill, currency_code='USD')}")


@app.command()
def tip_calculator(
    bill: Annotated[float, typer.Argument(help="Bill amount", min=0)],
    tip: Annotated[int, typer.Argument(help="Tip (%)", min=0)],
    people: Annotated[int, typer.Argument(help="Number of people", min=2, clamp=True)],
) -> None:
    """
    Calculates tip amount and total per person than prints the results.
    """
    # values = get_calculator_values()
    results = calculate_tip(bill, tip, people)
    print_tip_results(results)


if __name__ == "__main__":
    app()
