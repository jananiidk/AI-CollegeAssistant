from langchain.tools import tool


@tool
def fee_balance_calculator(
    total_course_fee: float,
    amount_paid: float
) -> str:
    """
    Use this tool when a user asks for
    pending college fee.
    """

    pending_fee = (
        total_course_fee -
        amount_paid
    )

    return (
        f"Pending Fee Amount: "
        f"₹{pending_fee:.2f}"
    )