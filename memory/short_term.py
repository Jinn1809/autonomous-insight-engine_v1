from typing import TypedDict, List, Optional

class AgentState(TypedDict):
    user_request: str
    plan: List[str]
    research_data: str
    draft: str
    critique: str
    revision_count: int
    approved: bool
