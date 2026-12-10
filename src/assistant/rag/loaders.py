from pathlib import Path


def load_text(path):
    file = Path(path)
    if file.suffix.lower() not in {".txt", ".md"}:
        raise ValueError("Chỉ hỗ trợ tài liệu .txt và .md.")
    with file.open(encoding="utf-8-sig") as source:
        text = source.read(30_001).strip()
    if not text or len(text) > 30_000:
        raise ValueError("Tài liệu cần chứa từ 1 đến 30.000 ký tự.")
    return file.name, text
