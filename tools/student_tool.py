from langchain.tools import tool
from data.student_data import students


@tool
def student_information_tool(
    student_id: str
) -> str:
    """
    Retrieve student details
    using student ID.
    """

    student = students.get(student_id)

    if student:

        return (
            f"Student ID: {student_id}\n"
            f"Name: {student['name']}\n"
            f"Department: {student['department']}\n"
            f"Year: {student['year']}"
        )

    return "Student not found."