from openai import OpenAI

client = OpenAI()

def get_legal_answer(query, context):
    prompt = f"""
    You are an Indian legal assistant.
    Use the context below to answer:

    Context:
    {context}

    Question:
    {query}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content