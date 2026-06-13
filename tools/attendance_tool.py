from langchain.tools import tool


@tool
def attendance_calculator(
    total_classes: int,
    attended_classes: int
) -> str:
    """
    Use this tool when a user asks for attendance
    percentage or exam eligibility.
    """

    percentage = (
        attended_classes / total_classes
    ) * 100

    status = (
        "Eligible for Exam"
        if percentage >= 75
        else "Not Eligible for Exam"
    )

    return (
        f"Attendance Percentage: "
        f"{percentage:.2f}%\n"
        f"Exam Eligibility: {status}"
    )