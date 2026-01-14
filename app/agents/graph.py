from langgraph.graph import StateGraph, START, END
from app.agents.state import StudentState
from app.agents.nodes import analyze_performance, retrieve_content, generate_recommendation


workflow = StateGraph(StudentState)

workflow.add_node("analyze", analyze_performance)
workflow.add_node("retrieve", retrieve_content)
workflow.add_node("generate", generate_recommendation)

workflow.add_edge(START, "analyze")
workflow.add_edge("analyze", "retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

graph = workflow.compile()