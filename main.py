import asyncio

from core.graph_engine.main_graph import compiled_graph

async def main():
    while True:
        user_input: str = input("User Message: ") # Suggestion: Give me an overview of Model Context Protocol and A2A protocol. Finally explain the major differences between both protocols.
        response: dict = await compiled_graph.ainvoke(input={"user_message": user_input})
        print("AI Message:", response["messages"][-1].content)
        print("-" * 50)

if __name__ == "__main__":
    asyncio.run(main())