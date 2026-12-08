import re

CITATION_RE = re.compile(r"\[([A-Za-z0-9_. -]+),\s*p\.(\d+)\]", re.IGNORECASE)

def format_context(chunks):
    return "\n\n".join(
        f"[Source: {c['source']}, Page {c['page']}] {c['text']}" for c in chunks
    )

def build_prompt(question, chunks):
    context = format_context(chunks)
    return f'''Answer the question using only the context below.
Cite the source after each fact you use, in the format [filename.pdf, p.3].
Do not invent sources or page numbers. If the context does not contain the answer, say you do not have enough information.

CONTEXT:
{context}

QUESTION: {question}
ANSWER:'''

def validate_answer(answer, chunks):
    allowed = {(c["source"], str(c["page"])) for c in chunks}
    found = CITATION_RE.findall(answer)
    citations = [{"source": source.strip(), "page": int(page)} for source, page in found]
    invalid = [c for c in citations if (c["source"], str(c["page"])) not in allowed]
    sources = []
    for citation in citations:
        item = {"source": citation["source"], "page": citation["page"]}
        if item not in sources:
            sources.append(item)
    return {"answer": answer, "citations": citations, "sources": sources,
            "fake_citations": invalid, "is_valid": len(invalid) == 0}
