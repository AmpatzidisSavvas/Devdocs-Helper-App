import json
import re
from pathlib import Path
import httpx
from google import genai
import numpy as np

from devdocs_rag.config import settings
from devdocs_rag.sanitize import sanitize_text

SUPPORTED_EXTENSIONS = {".md", ".txt", ".html"}


def chunk_markdown(text: str, file_name: str, max_chars: int = 1200) -> list[dict]:
    lines = text.splitlines()
    sections: list[tuple[str | None, list[str]]] = []
    current_section: str | None = None
    current_lines: list[str] = []
    in_code_block = False

    for line in lines:
        if line.strip().startswith("```"):
            in_code_block = not in_code_block

        if not in_code_block and re.match(r"^#{1,3}\s+", line):
            if current_lines:
                sections.append((current_section, current_lines))
            current_section = re.sub(r"^#{1,3}\s+", "", line).strip()
            current_lines = [line]
        else:
            current_lines.append(line)

    if current_lines:
        sections.append((current_section, current_lines))

    chunks: list[dict] = []
    for section, sec_lines in sections:
        block = "\n".join(sec_lines).strip()
        if not block:
            continue

        if len(block) <= max_chars or "```" in block:
            chunks.append({"file": file_name, "section": section, "text": block})
        else:
            paragraphs = block.split("\n\n")
            buf = ""
            for p in paragraphs:
                if len(buf) + len(p) + 2 <= max_chars:
                    buf = f"{buf}\n\n{p}".strip()
                else:
                    if buf:
                        chunks.append({"file": file_name, "section": section, "text": buf})
                    buf = p
            if buf:
                chunks.append({"file": file_name, "section": section, "text": buf})

    return chunks


def _embed_with_gemini(texts: list[str]) -> list[list[float]]:
    if not settings.GEMINI_API_KEY:
        raise RuntimeError("Λείπει το GEMINI_API_KEY στο περιβάλλον ή στο .env")
    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    vectors: list[list[float]] = []
    batch_size = 32
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        res = client.models.embed_content(
            model=settings.GEMINI_EMBEDDING_MODEL,
            contents=batch,
        )
        vectors.extend([e.values for e in res.embeddings])
    return vectors


def _embed_with_ollama(texts: list[str]) -> list[list[float]]:
    vectors: list[list[float]] = []
    with httpx.Client(base_url=settings.OLLAMA_BASE_URL, timeout=60.0) as client:
        for text in texts:
            resp = client.post(
                "/api/embeddings",
                json={"model": settings.OLLAMA_EMBEDDING_MODEL, "prompt": text},
            )
            resp.raise_for_status()
            vectors.append(resp.json()["embedding"])
    return vectors


def build_index(
    docs_dir: Path = settings.DOCS_DIR,
    storage_dir: Path = settings.STORAGE_DIR,
    embed_provider: str = "gemini",
) -> int:
    all_chunks: list[dict] = []

    for path in sorted(docs_dir.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            raw_text = path.read_text(encoding="utf-8", errors="ignore")
            clean_text = sanitize_text(raw_text)
            rel_name = str(path.relative_to(docs_dir))
            all_chunks.extend(chunk_markdown(clean_text, rel_name))

    if not all_chunks:
        raise ValueError(f"Δεν βρέθηκαν έγγραφα στον φάκελο {docs_dir}")

    texts = [c["text"] for c in all_chunks]
    if embed_provider == "ollama":
        embeddings = _embed_with_ollama(texts)
    else:
        embeddings = _embed_with_gemini(texts)

    matrix = np.array(embeddings, dtype=np.float32)
    norms = np.linalg.norm(matrix, axis=1, keepdims=True) + 1e-10
    normalized_matrix = matrix / norms

    storage_dir.mkdir(parents=True, exist_ok=True)
    np.save(storage_dir / "embeddings.npy", normalized_matrix)
    (storage_dir / "chunks.json").write_text(
        json.dumps(all_chunks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (storage_dir / "meta.json").write_text(
        json.dumps({"embed_provider": embed_provider}, ensure_ascii=False),
        encoding="utf-8",
    )
    return len(all_chunks)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Build DevDocsRAG vector index")
    parser.add_argument(
        "--embed-provider",
        choices=["gemini", "ollama"],
        default="gemini",
        help="Πάροχος embeddings για την ευρετηρίαση",
    )
    args = parser.parse_args()
    count = build_index(embed_provider=args.embed_provider)
    print(f"Ευρετηριάστηκαν {count} chunks ({args.embed_provider}) στο '{settings.STORAGE_DIR}'.")