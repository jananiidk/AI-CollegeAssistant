from langchain.tools import tool


@tool
def hostel_fee_calculator(
    monthly_hostel_fee: float,
    months_stayed: int
) -> str:
    """
    Use this tool to calculate
    hostel fee amount.
    """

    total_fee = (
        monthly_hostel_fee *
        months_stayed
    )

    return (
        f"Total Hostel Fee: "
        f"₹{total_fee:.2f}"
    )