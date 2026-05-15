import json
from pathlib import Path
from typing import List

from app.schemas import DocumentChunk


def read_markdown_files(data_dir: str = "data") -> list[tuple[str, str]]:
    """
    读取 data/ 目录下的所有 Markdown 文件。

    返回格式：
    [
        ("street_lamp_intro.md", "文件内容..."),
        ...
    ]
    """
    root = Path(data_dir)

    if not root.exists():
        raise FileNotFoundError(f"目录不存在: {data_dir}")

    markdown_files = list(root.glob("*.md"))

    documents = []
    for file_path in markdown_files:
        content = file_path.read_text(encoding="utf-8")
        documents.append((file_path.name, content))

    return documents


def split_text_by_paragraph(
    text: str,
    max_chars: int = 500,
    overlap: int = 80,
) -> list[str]:
    """
    按段落优先切分文本。
    如果段落组合后超过 max_chars，就形成一个 chunk。
    overlap 用于保留上一段的一点上下文。
    """
    paragraphs = [
        p.strip()
        for p in text.split("\n\n")
        if p.strip()
    ]

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        if not current_chunk:
            current_chunk = paragraph
            continue

        candidate = current_chunk + "\n\n" + paragraph

        if len(candidate) <= max_chars:
            current_chunk = candidate
        else:
            chunks.append(current_chunk)

            if overlap > 0:
                tail = current_chunk[-overlap:]
                current_chunk = tail + "\n\n" + paragraph
            else:
                current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def build_chunks_from_markdown(
    data_dir: str = "data",
    max_chars: int = 500,
    overlap: int = 80,
) -> List[DocumentChunk]:
    """
    读取 Markdown 文件，并切分成 Chunk。
    """
    documents = read_markdown_files(data_dir=data_dir)

    all_chunks: list[DocumentChunk] = []

    for source, content in documents:
        text_chunks = split_text_by_paragraph(
            text=content,
            max_chars=max_chars,
            overlap=overlap,
        )

        source_stem = Path(source).stem

        for index, chunk_content in enumerate(text_chunks, start=1):
            chunk = DocumentChunk(
                chunk_id=f"{source_stem}-{index:04d}",
                source=source,
                content=chunk_content,
            )
            all_chunks.append(chunk)

    return all_chunks


def save_chunks_to_json(
    chunks: List[DocumentChunk],
    output_path: str = "data/chunks.json",
) -> None:
    """
    把 Chunk 保存成 JSON 文件，方便检查。
    """
    path = Path(output_path)

    data = [
        chunk.model_dump()
        for chunk in chunks
    ]

    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )