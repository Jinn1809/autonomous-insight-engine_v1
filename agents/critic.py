from agents.mock_llm import MockLLM

llm = MockLLM(model="gpt-4o")

def critic_node(state):
    print("--- CRITIC ---")
    prompt = f"""
    Critique this draft for factual accuracy, clarity, and missing sources.
    Provide constructive feedback. If it looks good, say "No major issues".
    
    Draft:
    {state['draft']}
    """
    
    response = llm.invoke(prompt)
    critique = response.content

    return {"critique": critique}
