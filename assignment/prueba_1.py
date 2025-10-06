# from src.conversation_runner import run_single_turn
# result = run_single_turn("Hi, I need bananas", "test-thread-123")
# print(result)
import asyncio
from src.graph import graph

config = {"configurable": {"thread_id": "test-thread-123"}}
state = {"messages": [("user", "Hi, I need bananas")]}

result = asyncio.run(graph.ainvoke(state, config))
print(result)