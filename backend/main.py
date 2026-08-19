from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas.agent_schema import (
    ChatRequest,
    RequirementRequest,
    AgentWorkflow
)

from services.qwen_service import ask_qwen
from services.agent_service import generate_agent_workflow


app = FastAPI(
    title="AI Agent Builder",
    description="AI Agent Builder API",
    version="1.0.0"
)


# =========================================================
# CORS CONFIGURATION
# =========================================================

ALLOWED_ORIGINS = [
    # Local frontend
    "http://localhost:5173",
    "http://127.0.0.1:5173",

    # Vercel production frontend
    "https://aichatbot-rosy-two.vercel.app",
]


app.add_middleware(
    CORSMiddleware,

    allow_origins=ALLOWED_ORIGINS,

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],

    expose_headers=["*"],

    max_age=3600,
)


# =========================================================
# HOME
# =========================================================

@app.get("/")
def home():
    return {
        "success": True,
        "message": "AI Agent Builder API is running",
        "model": "Qwen"
    }


# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/health")
def health():
    return {
        "success": True,
        "status": "healthy",
        "backend": "FastAPI",
        "ai_model": "Qwen"
    }


# =========================================================
# CHAT
# =========================================================

@app.post("/chat")
async def chat(request: ChatRequest):

    try:

        answer = await ask_qwen(request.message)

        return {
            "success": True,
            "message": request.message,
            "response": answer,
            "model": "Qwen"
        }

    except Exception as e:

        print("CHAT ERROR:", str(e))

        raise HTTPException(
            status_code=500,
            detail=f"AI Error: {str(e)}"
        )


# =========================================================
# REQUIREMENT ANALYZER
# =========================================================

@app.post("/analyze-requirement")
async def analyze_requirement(
    request: RequirementRequest
):

    try:

        workflow = await generate_agent_workflow(
            request.requirement
        )

        return {
            "success": True,
            "workflow": workflow
        }

    except Exception as e:

        print("REQUIREMENT ERROR:", str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# =========================================================
# GENERATE WORKFLOW
# =========================================================

@app.post("/generate-workflow")
async def generate_workflow(
    request: RequirementRequest
):

    try:

        workflow = await generate_agent_workflow(
            request.requirement
        )

        return workflow

    except Exception as e:

        print("WORKFLOW ERROR:", str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )