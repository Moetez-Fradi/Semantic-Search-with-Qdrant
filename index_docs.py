from src.vector_db import setup_collection, upsert_embeddings
from src.embeddings import embed_texts
from utils.read_data import load_cheats_from_folder

# the chunk size should be modified depending on the variability and length of the data
cheats = load_cheats_from_folder(folder="data", chunk_size=40)

vectors = embed_texts(cheats)
setup_collection(dim=vectors.shape[1])
upsert_embeddings(zip(vectors, cheats))