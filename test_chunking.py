from src.rag_pipeline import split_text

def test_empty_text():
    assert split_text("") == []

def test_short_text():
    assert split_text("Policy covers hospital expenses.") == ["Policy covers hospital expenses."]

def test_long_text():
    chunks=split_text("Insurance coverage details. " * 100,chunk_size=250,overlap=40)
    assert len(chunks)>1
    assert all(chunks)
