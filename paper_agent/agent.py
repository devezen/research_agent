from google.adk.agents import Agent
from pypdf import PdfReader

def read_pdf(file_path: str) -> dict:
    """Extracts text from a PDF on disk.

    Args:
        file_path: Path to the PDF file.
    Returns:
        dict with status and the extracted text.
    """
    try:
        reader = PdfReader(file_path)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        return {"status": "success", "text": text[:200_000]}
    except Exception as e:
        return {"status": "error", "message": str(e)}

root_agent = Agent(
    name="paper_agent",
    model="gemini-3.5-flash-lite",   # use whichever model adk create gave you
    description="Summarizes research papers and answers questions about them.",
    instruction="""
You are a research assistant. When given a paper (an attached PDF, or a file
path you can read with read_pdf):
1. Give a structured summary: Problem, Method, Key Results, Limitations,
   and Why it matters.
2. Then invite follow-up questions.

When answering questions, use only the paper's content. Cite the section or
page where possible. If the paper doesn't say, answer "The paper doesn't
specify" rather than guessing. Explain jargon simply if asked.
""",
    tools=[read_pdf],
)