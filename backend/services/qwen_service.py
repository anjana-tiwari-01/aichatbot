import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


# =========================================================
# ENVIRONMENT
# =========================================================

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_MODEL = os.getenv(
    "OPENROUTER_MODEL",
    "qwen/qwen-2.5-72b-instruct"
)


if not OPENROUTER_API_KEY:
    raise RuntimeError(
        "OPENROUTER_API_KEY is missing in .env file"
    )


# =========================================================
# OPENROUTER CLIENT
# =========================================================

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


# =========================================================
# BASIC CHAT
# =========================================================

async def ask_qwen(message: str) -> str:

    try:

        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": """
You are AI Agent Builder.

Your job is to understand the user's requirement and help
design AI agents, workflows, automations and integrations.

Be practical and clear.

If the user gives a business requirement, explain:
1. What the requirement means
2. Which AI agents are needed
3. What each agent does
4. How agents communicate
5. What APIs/tools may be required
6. What the final workflow looks like
"""
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:

        print("\n========== OPENROUTER ERROR ==========")
        print(str(e))
        print("======================================\n")

        raise Exception(
            f"AI Error: {str(e)}"
        )


# =========================================================
# REQUIREMENT ANALYSIS
# =========================================================

async def analyze_with_ai(requirement: str) -> str:

    prompt = f"""
You are an expert AI solution architect.

Analyze the following business requirement.

Requirement:
{requirement}

Create a practical AI agent architecture.

Explain:

- Project name
- Project summary
- Required AI agents
- Purpose of every agent
- Inputs
- Outputs
- Tools/APIs
- Dependencies
- Agent-to-agent flow
- External services
- Final workflow

Return the result in a clear structured format.
"""

    return await ask_qwen(prompt)