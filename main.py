from src.vector_db import search
from src.embeddings import embed_texts
import warnings

# supress some warnings
warnings.simplefilter(action='ignore', category=FutureWarning)

prompt = input("type your query: \n")
prompt_vector = embed_texts(prompt)

res = search(prompt_vector, top_k=3)

for score_point in res:
    print(score_point.payload['text'] + "\n")