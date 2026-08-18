import json
from services.qwen_service import ask_qwen


# =========================================================
# GENERATE AGENT WORKFLOW
# =========================================================

async def generate_agent_workflow(requirement: str):

    prompt = f"""
You are an expert AI Agent Architect.

The user has provided this requirement:

{requirement}

Design an end-to-end AI agent workflow.

The system must convert the user's plain-language requirement
into optimized AI agents.

Return ONLY valid JSON.

Use exactly this structure:

{{
    "project_name": "string",
    "summary": "string",

    "agents": [
        {{
            "id": "agent_1",
            "name": "string",
            "description": "string",
            "purpose": "string",
            "model": "Qwen",
            "inputs": [],
            "outputs": [],
            "tools": [],
            "dependencies": []
        }}
    ],

    "nodes": [
        {{
            "id": "node_1",
            "agent_id": "agent_1",
            "label": "string"
        }}
    ],

    "edges": [
        {{
            "source": "node_1",
            "target": "node_2"
        }}
    ],

    "recommended_tools": []
}}

Important:

- Create multiple specialized agents when required.
- Do not create unnecessary agents.
- Include external APIs/tools when useful.
- Create logical dependencies.
- Nodes represent agents in the visual workflow.
- Edges represent the execution flow.
- Keep the architecture practical.
"""

    try:

        response = await ask_qwen(prompt)

        # Remove markdown code fences if AI returns them
        response = response.strip()

        if response.startswith("```json"):
            response = response[7:]

        elif response.startswith("```"):
            response = response[3:]

        if response.endswith("```"):
            response = response[:-3]

        response = response.strip()

        workflow = json.loads(response)

        return workflow

    except json.JSONDecodeError as e:

        print("\n========== WORKFLOW JSON ERROR ==========")
        print("AI returned:")
        print(response)
        print("=========================================\n")

        raise Exception(
            f"AI returned invalid workflow JSON: {str(e)}"
        )

    except Exception as e:

        print("\n========== AGENT WORKFLOW ERROR ==========")
        print(str(e))
        print("==========================================\n")

        raise Exception(
            f"Workflow generation failed: {str(e)}"
        )