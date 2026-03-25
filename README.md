To run the example correcly, first you have to create the .env files using the same fields of env.example in the same locations and insert your gemini api key, a gemini model and the MCP server url from tavily (https://app.tavily.com/home). 
After creating .env files and configuring it, then you're ready to run. Execute the command line `uv run main.py` and start asking:

The flow is constituted with 3 agents:
1. Planner Agent, creaties a todo list that the next agent is going to work on.
2. Executor agent, executes all the work following the todo list and the virtual file system.
3. Validator agent, evaluates the output. If the result is incomplete, it appends new steps to the To-Do list and triggers the Executor again.
