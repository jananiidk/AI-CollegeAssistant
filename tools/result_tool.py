from langchain.tools import tool


@tool
def result_calculator(
    mark1: float,
    mark2: float,
    mark3: float,
    mark4: float,
    mark5: float
) -> str:
    """
    Use this tool to calculate average marks,
    grade and pass/fail status.
    """

    average = (
        mark1 +
        mark2 +
        mark3 +
        mark4 +
        mark5
    ) / 5

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    result = (
        "Pass"
        if average >= 50
        else "Fail"
    )

    return (
        f"Average Marks: {average:.2f}\n"
        f"Grade: {grade}\n"
        f"Result: {result}"
    )