from enum import Enum
from pydantic import BaseModel
from typing import Optional, List, Dict

class AgentTypes(str, Enum):
    GITHUB = "github"
    SCOPE = "scope"
    HOST = "host"
    SLACK = "slack"
    LLM = "llm"

class MCPMessage(BaseModel):
    sender: AgentTypes
    receiver: AgentTypes
    type: str
    playload: dict
    trace_id: Optional[str] = None