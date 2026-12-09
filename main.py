import ollama

language_model = "hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF:latest"
embeddings_model = "hf.co/CompendiumLabs/bge-base-en-v1.5-gguf:latest"

datasets = []
with open("D:\\AgenticAI\\Tamil_cinema_gpt\\Tamil_cinema.txt", "r", encoding="utf-8") as f:
    datasets = f.readlines()

vector_db = []

def add_chunk_to_vector_db(chunk):
    embedding = ollama.embed(model=embeddings_model, input=chunk)['embeddings'][0]
    vector_db.append((chunk, embedding))

for i, chunk in enumerate(datasets):
    add_chunk_to_vector_db(chunk)

def cosine_similarity(vec1, vec2):
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    magnitude1 = sum(a ** 2 for a in vec1) ** 0.5
    magnitude2 = sum(b ** 2 for b in vec2) ** 0.5
    if magnitude1 == 0 or magnitude2 == 0:
        return 0
    return dot_product / (magnitude1 * magnitude2)

def retriver(query, top_k=3):
    query_embedding = ollama.embed(model=embeddings_model, input=query)['embeddings'][0]
    similarities = []
    for chunk, embedding in vector_db:
        sim = cosine_similarity(query_embedding, embedding)
        similarities.append((chunk, sim))
    similarities.sort(key=lambda x: x[1], reverse=True)
    return [chunk for chunk, _ in similarities[:top_k]]

instruction_prompt = "You are a helpful assistant that answers questions based on the provided context. Use the retrieved chunks to formulate your answer. If the information is not sufficient, say you don't know."

print("Enter a query (or type 'exit' to quit):")
user_query = input("> ")

stream = ollama.chat(
  model=language_model,
  messages=[
    {'role': 'system', 'content': instruction_prompt},
    {'role': 'user', 'content': user_query},
  ],
  stream=True,
)

print('Chatbot response:')
for chunk in stream:
  print(chunk['message']['content'], end='', flush=True)