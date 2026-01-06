from tools.web_search import search_web

def researcher_node(state):
    print("--- RESEARCHER ---")
    results = []
    for step in state["plan"]:
        # We search for each step in the plan
        print(f"Searching for: {step}")
        results.append(search_web(step))
    
    return {"research_data": "\n\n".join(results)}
