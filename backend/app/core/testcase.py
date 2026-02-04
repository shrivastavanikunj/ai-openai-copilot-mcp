from app.core.openai_client import ask_llm

def generate_test_cases(gherkin: str):
    prompt = """Generate structured test cases in JSON."""
    return ask_llm(prompt + "\n" + gherkin)
