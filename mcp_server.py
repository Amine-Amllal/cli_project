from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]

@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the document content with a new string"
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, include whitespace"),
    new_str: str = Field(description="The new text to insert in place of the old text")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
    
@mcp.resource("docs://documents")
def list_documents() -> list[str]:
    return list(docs.keys())


@mcp.resource("docs://documents/{doc_id}")
def get_document(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc '{doc_id}' not found")
    return docs[doc_id]


@mcp.prompt(name="rewrite_as_markdown")
def rewrite_as_markdown_prompt(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc '{doc_id}' not found")
    return (
        f"Rewrite the following document in well-structured Markdown format, "
        f"using appropriate headers, bullet points, and emphasis:\n\n{docs[doc_id]}"
    )


@mcp.prompt(name="summarize")
def summarize_prompt(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc '{doc_id}' not found")
    return f"Provide a concise summary of the following document:\n\n{docs[doc_id]}"


if __name__ == "__main__":
    import sys
    from typing import Literal
    _transports = {"stdio", "sse", "streamable-http"}
    _arg = sys.argv[1] if len(sys.argv) > 1 else "stdio"
    if _arg not in _transports:
        print(f"Unknown transport '{_arg}'. Choose: stdio, sse, streamable-http")
        sys.exit(1)
    transport: Literal["stdio", "sse", "streamable-http"] = _arg  # type: ignore[assignment]
    mcp.run(transport=transport)  # type: ignore[arg-type]
