import os
import torch

BASE_DIR = "/content/drive/MyDrive/TutAI"
DATA_DIR = f"{BASE_DIR}/data"
os.makedirs(DATA_DIR, exist_ok=True)

MODEL_PATH = "AdhamHesham/gemma3_1B_tutai"
FAISS_INDEX_PATH = f"{DATA_DIR}/faiss_index.bin"
CHUNKS_PATH = f"{DATA_DIR}/chunks.pkl"

CHUNK_MAX_TOKENS = int(os.getenv("CHUNK_MAX_TOKENS", 200))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 30))

DEFAULT_K = int(os.getenv("DEFAULT_K", 5))
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", 0.62))

# Optional API keys for search or other tools
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # Only if some tools still use Gemini

EMBEDDER_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TORCH_DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Only needed if you still use Gemini for other tools like quiz
LLM_MODEL_NAME = "gemini-2.5-flash"