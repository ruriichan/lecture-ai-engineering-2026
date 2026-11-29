"""実験記録を検索するMCPサーバー"""

from pathlib import Path

from docx import Document
from mcp.server.mcpserver import MCPServer


EXPERIMENT_DIR = Path(__file__).resolve().parent.parent / "data" / "experiments"

server = MCPServer(
    "experiment-records",
    instructions="実験記録のWordファイルを検索するサーバーです。",
)


def read_docx(path: Path) -> str:
    """Wordファイルから文章を取り出す。"""
    doc = Document(path)
    return "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )


@server.tool()
def search_experiments(query: str) -> str:
    """実験記録から指定したキーワードを検索する。"""
    results = []

    for path in EXPERIMENT_DIR.glob("*.docx"):
        text = read_docx(path)

        if query.lower() in text.lower():
            results.append(
                f"【ファイル】{path.name}\n{text}"
            )

    if not results:
        return f"「{query}」に一致する実験記録は見つかりませんでした。"

    return "\n\n---\n\n".join(results)


def main() -> None:
    server.run()


if __name__ == "__main__":
    main()