from openai import OpenAI
client = OpenAI()

def embed(text: str):
    return client.embeddings.create(
        model="text-embedding-3-large",
        input=text
    ).data[0].embedding
