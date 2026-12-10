from langchain_core.messages import AIMessage


def final_response(state):
    answer = "\n\n".join(state["agent_results"])
    return {"final_answer": answer, "messages": [AIMessage(content=answer)]}
