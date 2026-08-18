from pydantic import BaseModel, Field
from typing import List


# =========================================================
# CHAT
# =========================================================

class ChatRequest(BaseModel):

    message: str = Field(
        ...,
        min_length=1
    )


# =========================================================
# REQUIREMENT
# =========================================================

class RequirementRequest(BaseModel):

    requirement: str = Field(
        ...,
        min_length=1
    )


# =========================================================
# AGENT
# =========================================================

class Agent(BaseModel):

    id: str

    name: str

    description: str

    purpose: str

    model: str = "Qwen"

    inputs: List[str] = []

    outputs: List[str] = []

    tools: List[str] = []

    dependencies: List[str] = []


# =========================================================
# WORKFLOW NODE
# =========================================================

class WorkflowNode(BaseModel):

    id: str

    agent_id: str

    label: str


# =========================================================
# WORKFLOW EDGE
# =========================================================

class WorkflowEdge(BaseModel):

    source: str

    target: str


# =========================================================
# COMPLETE WORKFLOW
# =========================================================

class AgentWorkflow(BaseModel):

    project_name: str

    summary: str

    agents: List[Agent]

    nodes: List[WorkflowNode]

    edges: List[WorkflowEdge]

    recommended_tools: List[str] = []