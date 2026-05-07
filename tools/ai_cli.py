import requests
import sys
from pathlib import Path
from context_picker import load_code_context

MODEL = "qwen2.5-coder:7b"
OLLAMA_URL = "http://localhost:11434/api/generate"

DOC_FILES = [
    "architecture.md",
    "tasks.md",
    "rules.md",
    "usage_pattern.md"
]

def load_context():
    base_dir = Path(__file__).resolve().parent.parent
    docs_dir = base_dir / "docs"

    context_parts = []

    for file_name in DOC_FILES:
        file_path = docs_dir / file_name

        if file_path.exists():
            content = file_path.read_text(encoding="utf-8")
            context_parts.append(f"\n--- {file_name} ---\n{content}\n")

    return "\n".join(context_parts)

def ask_ai(user_prompt: str):
    context = load_context()

    # 🔥 HIER FEHLTE DIE ZEILE
    code_context = load_code_context(user_prompt)

    prompt = f"""
You are a senior Python engineer.

PROJECT CONTEXT:
{context}

RELEVANT CODE:
{code_context}

TASK:
{user_prompt}

STRICT OUTPUT RULES:
- Output ONLY the code
- Do NOT add explanations
- Do NOT add usage examples
- Do NOT add CLI or tests
- Do NOT describe files or structure
- Return only code changes or full modules if required
- Keep output minimal and focused
- If multiple files are needed, clearly separate them with comments only
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code != 200:
        raise Exception(f"Ollama API error: {response.text}")

    return response.json()["response"]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ai_cli.py <task>")
        sys.exit(1)

    user_input = " ".join(sys.argv[1:])
    result = ask_ai(user_input)

    print(result)