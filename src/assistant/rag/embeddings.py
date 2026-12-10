import unicodedata
from functools import lru_cache

import numpy as np
import onnxruntime as ort
from huggingface_hub import snapshot_download
from tokenizers import Tokenizer

from src.assistant.config.settings import MODEL_CACHE

MODEL = "intfloat/multilingual-e5-small"
MODEL_REVISION = "ccc66d3"
VECTOR_SIZE = 384
ONNX_FILE = "onnx/model_qint8_avx512_vnni.onnx"
TOKENIZER_FILE = "onnx/tokenizer.json"


def normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text.lower()).replace("đ", "d")
    return "".join(char for char in decomposed if not unicodedata.combining(char))


@lru_cache(maxsize=1)
def load_encoder():
    directory = MODEL_CACHE / "multilingual-e5-small"
    files = [ONNX_FILE, TOKENIZER_FILE]
    if not all((directory / name).is_file() for name in files):
        snapshot_download(MODEL, revision=MODEL_REVISION, local_dir=directory, allow_patterns=files)

    tokenizer = Tokenizer.from_file(str(directory / TOKENIZER_FILE))
    tokenizer.enable_truncation(max_length=512)
    tokenizer.enable_padding(pad_id=tokenizer.token_to_id("<pad>"), pad_token="<pad>")
    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    session = ort.InferenceSession(str(directory / ONNX_FILE), options, providers=["CPUExecutionProvider"])
    return tokenizer, session


def encode(texts: list[str], prefix: str) -> list[list[float]]:
    tokenizer, session = load_encoder()
    vectors = []
    for start in range(0, len(texts), 16):
        tokens = tokenizer.encode_batch([f"{prefix}: {text}" for text in texts[start:start + 16]])
        mask = np.array([token.attention_mask for token in tokens], dtype=np.int64)
        inputs = {
            "input_ids": np.array([token.ids for token in tokens], dtype=np.int64),
            "attention_mask": mask,
            "token_type_ids": np.array([token.type_ids for token in tokens], dtype=np.int64),
        }
        (hidden,) = session.run(["last_hidden_state"], inputs)
        # Ignore padding when averaging token embeddings.
        pooled = (hidden * mask[..., None]).sum(axis=1) / mask.sum(axis=1, keepdims=True)
        normalized = pooled / np.linalg.norm(pooled, axis=1, keepdims=True)
        vectors.extend(normalized.tolist())
    return vectors
