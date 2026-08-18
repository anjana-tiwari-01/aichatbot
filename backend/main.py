from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas.agent_schema import (
    ChatRequest,
    RequirementRequest
)

from services.qwen_service import ask_qwen
from services.agent_service import generate_agent_workflow


# =========================================================
# APP
# =========================================================

app = FastAPI(
    title="AI Agent Builder",
    description="AI Agent Builder using OpenRouter + Qwen",
    version="1.0.0"
)


# =========================================================
# CORS
# =========================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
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
# HEALTH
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

        answer = await ask_qwen(
            request.message
        )

        return {
            "success": True,
            "response": answer
        }

    except Exception as e:

        print("\n========== CHAT ERROR ==========")
        print(str(e))
        print("================================\n")

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# =========================================================
# ANALYZE REQUIREMENT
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

        print("\n========== REQUIREMENT ERROR ==========")
        print(str(e))
        print("=======================================\n")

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

        return {
            "success": True,
            "workflow": workflow
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )