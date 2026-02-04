from app.core.openai_client import ask_llm

def generate_acceptance(context: str):
    prompt = """You are a QA architect.
Generate BDD acceptance criteria in Gherkin."""
    return ask_llm(prompt + "\n" + context)
