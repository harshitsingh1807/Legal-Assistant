from fastapi import APIRouter
from openai import OpenAI

client = OpenAI()
router = APIRouter()

@router.post("/generate-agreement")
def generate_agreement(name: str, rent: str):

    prompt = f"""
    Create a rental agreement in India between landlord and tenant.
    Name: {name}
    Rent: {rent}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return {"document": response.choices[0].message.content}