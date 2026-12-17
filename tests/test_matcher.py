from matcher import chunk, find_skills


def test_skills_match_whole_words():
    assert find_skills("Python, Power BI and storage") == {"python", "power bi"}


def test_chunks_cover_text():
    words = [str(i) for i in range(130)]
    assert set(" ".join(chunk(" ".join(words))).split()) == set(words)
    assert chunk("") == []
