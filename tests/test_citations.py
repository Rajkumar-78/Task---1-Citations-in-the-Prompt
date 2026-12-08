from src.citations import format_context, validate_answer

def test_context_has_source_and_page():
    context = format_context([{"source":"leave_policy.pdf","page":3,"text":"Leave details"}])
    assert "[Source: leave_policy.pdf, Page 3]" in context

def test_valid_citation_is_accepted():
    chunks = [{"source":"leave_policy.pdf","page":4,"text":"12 days"}]
    result = validate_answer("12 days [leave_policy.pdf, p.4].", chunks)
    assert result["is_valid"] is True
    assert result["sources"] == [{"source":"leave_policy.pdf","page":4}]

def test_fake_citation_is_flagged():
    chunks = [{"source":"leave_policy.pdf","page":4,"text":"12 days"}]
    result = validate_answer("12 days [fake.pdf, p.9].", chunks)
    assert result["is_valid"] is False
    assert len(result["fake_citations"]) == 1
