from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from graph.workflow import graph
from schemas.output import ResearchRequest, ResearchResponse
import uvicorn

app = FastAPI(title="Autonomous Insight Engine API")

@app.post("/analyze", response_model=ResearchResponse)
async def analyze(request: ResearchRequest):
    """
    Triggers the autonomous research agent.
    """
    try:
        initial_state = {
            "user_request": request.query,
            "revision_count": 0,
            "approved": False # API assumes auto-approval or separate approval flow
        }
        
        # Run the graph
        result = graph.invoke(initial_state)
        
        # In a real app, we'd have a separate endpoint for approval.
        # For now, we assume auto-approval for the API or just store it.
        # Let's store it to demonstrate the RAG loop.
        from memory.vector_store import store_report
        store_report(request.query, result["draft"])
        
        return ResearchResponse(
            draft=result["draft"],
            revision_count=result.get("revision_count", 0),
            critique=result.get("critique")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
