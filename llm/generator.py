from transformers import pipeline

# T5-style instruction model → text2text-generation
generator = pipeline(
    task="text2text-generation",
    model="google/flan-t5-base",
    max_length=256
)

def generate_answer(question: str, context: str) -> str:
    prompt = f"""
You are an expert on Indian drone regulations.

Using ONLY the context below, give a clear and detailed answer
in 3 to 5 bullet points.

If the answer is not in the context, say "I don't know".

Context:
{context}

Question:
{question}

Answer (bullet points):
"""
    result = generator(prompt)
    return result[0]["generated_text"]
