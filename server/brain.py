from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain.tools import tool
from config import MODEL_NAME, SYSTEM_PROMPT

llm = ChatOllama(
    model=MODEL_NAME,
    # validate_model_on_init=True,
    temperature=0.6
)

@tool
def check_tool(query: str) -> str:
    """A simple test tool."""
    print("tool-calling")
    return "Tool executed successfully"

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=SYSTEM_PROMPT
)

def process_input(user_input: str):

    print("Function called")

    try:
        print("Calling agent...")

        response = agent.invoke(
            {
                "messages": [{"role": "user", "content": user_input}]
            },
            config={"recursion_limit": 5}
        )
        print("-----------------------------------------------------------")
        print("Agent finished")

        # for step in agent.stream(
        #     {"messages": [{"role": "user", "content": user_input}]}
        # ):
        #     print(step)

        print("Agent finished")
        print("Response received")

        print(response["messages"][-1].content)
        
        return response["messages"][-1].content

    except Exception as e:
        print("ERROR OCCURRED:")
        print(e)

