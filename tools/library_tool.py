from langchain.tools import tool


@tool
def library_fine_calculator(
    delayed_days: int
) -> str:
    """
    Use this tool to calculate
    library fine amount.
    """

    fine = delayed_days * 5

    return (
        f"Library Fine Amount: ₹{fine}"
    )