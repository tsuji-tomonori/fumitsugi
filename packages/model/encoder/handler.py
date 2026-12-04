"""埋め込み推論。

入出力：入力テキストから検索用のベクトルを返す。
副作用：初回呼び出し時にモデルを読み込む。
"""

from functools import cache
from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

ROOT = Path(__file__).parent


@cache
def model():
    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    options.inter_op_num_threads = 1
    session = ort.InferenceSession(
        str(ROOT / "model.onnx"), sess_options=options, providers=["CPUExecutionProvider"]
    )
    tokenizer = Tokenizer.from_file(str(ROOT / "tokenizer.json"))
    tokenizer.enable_truncation(max_length=192)
    tokenizer.enable_padding(pad_id=3, pad_token="[PAD]")
    return session, tokenizer


def handler(event, context):
    texts = event["texts"]
    if not 1 <= len(texts) <= 24 or any(not isinstance(t, str) or len(t) > 600 for t in texts):
        raise ValueError("埋め込み入力が範囲外です。")
    session, tok = model()
    batch = tok.encode_batch(texts)
    ids = np.asarray([t.ids for t in batch], dtype=np.int64)
    mask = np.asarray([t.attention_mask for t in batch], dtype=np.int64)
    args = {"input_ids": ids, "attention_mask": mask, "token_type_ids": np.zeros_like(ids)}
    values = session.run(None, {v.name: args[v.name] for v in session.get_inputs()})[0]
    if values.ndim == 3:
        values = (values * mask[:, :, None]).sum(axis=1) / mask.sum(axis=1, keepdims=True).clip(1)
    return (values / np.linalg.norm(values, axis=1, keepdims=True).clip(1e-12)).round(6).tolist()
