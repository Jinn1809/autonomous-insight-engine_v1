from agents.mock_llm import MockLLM

llm = MockLLM(model="gpt-3.5-turbo")

def writer_node(state):
    print("--- WRITER ---")
    prompt = f"""
    Write a structured report using this research data.
    
    Research Data:
    {state['research_data']}
    
    User Request:
    {state['user_request']}
    
    If there is a critique, address it in this revision.
    Critique: {state.get('critique', 'None')}
    """
    
    response = llm.invoke(prompt)
    draft = response.content

    return {
        "draft": draft,
        "revision_count": state.get("revision_count", 0) + 1
    }
