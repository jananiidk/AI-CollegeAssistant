from langchain.agents import (
    create_tool_calling_agent,
    AgentExecutor
)

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from config.llm_config import get_llm

from tools.attendance_tool import (
    attendance_calculator
)

from tools.result_tool import (
    result_calculator
)

from tools.fee_tool import (
    fee_balance_calculator
)

from tools.library_tool import (
    library_fine_calculator
)

from tools.hostel_tool import (
    hostel_fee_calculator
)

from tools.student_tool import (
    student_information_tool
)


llm = get_llm()

tools = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator,
    student_information_tool
]


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are an AI-powered College Assistant.

            Your responsibility is to help students
            with attendance calculations,
            result analysis,
            fee calculations,
            hostel fee calculations,
            library fine calculations
            and student information retrieval.

            IMPORTANT:

            - Always use tools whenever calculations
              are required.

            - Never calculate manually.

            - If a user asks multiple requests
              in a single query, call all relevant
              tools and combine the outputs.

            - Provide well-formatted responses.
            """
        ),

        ("human", "{input}"),

        MessagesPlaceholder(
            variable_name="agent_scratchpad"
        )
    ]
)


agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)


agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=False
)


def run_assistant():

    print(" AI College Assistant ")

    while True:

        query = input(
            "Enter Query (exit to quit): "
        )

        if query.lower() == "exit":
            print("Goodbye!")
            break

        try:

            response = (
                agent_executor.invoke(
                    {
                        "input": query,
                        "chat_history": []
                    }
                )
            )

            print("\nResponse:")
            print(response["output"])
            print()

        except Exception as e:

            print(
                f"\nError: {e}\n"
            )


if __name__ == "__main__":
    run_assistant()