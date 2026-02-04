from fastapi import APIRouter
from app.core.context_builder import build_context
from app.core.acceptance import generate_acceptance
from app.core.testcase import generate_test_cases

router = APIRouter()

@router.post("/acceptance")
def acceptance(prompt: str):
    ctx = build_context(prompt)
    return generate_acceptance(ctx)

@router.post("/testcases")
def testcases(gherkin: str):
    return generate_test_cases(gherkin)
