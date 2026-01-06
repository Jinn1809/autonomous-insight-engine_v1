from agents.mock_llm import MockLLM
from memory.vector_store import retrieve_similar_reports

llm = MockLLM(model="gpt-4o-mini")

def planner_node(state):
    print("--- PLANNER ---")
    
    # Retrieve context
    past_reports = retrieve_similar_reports(state['user_request'])
    
    prompt = f"""
    Break this request into a clear step-by-step research plan. 
    Return ONLY the plan as a numbered list.
    
    Context from Past Reports:
    {past_reports}
    
    Request: {state['user_request']}
    """
    response = llm.invoke(prompt)
    plan = response.content.split("\n")
    # Clean up the plan to just be a list of strings
    plan = [p.strip() for p in plan if p.strip()]
    return {"plan": plan}
