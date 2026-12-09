from course_content import CHAPTERS

def test_curriculum_is_complete_and_nonempty():
    assert len(CHAPTERS) >= 13
    assert all(c["title"] and c["formula"] and c["visual"] and len(c["narration"].split()) > 80 for c in CHAPTERS)

def test_expected_research_topics_are_present():
    text = " ".join(c["narration"].lower() for c in CHAPTERS)
    for term in ["black", "heston", "merton", "bates", "hawkes", "wasserstein", "purged", "hunter", "guard", "nifty", "dupire"]:
        assert term in text

def test_no_duplicate_chapter_titles():
    titles=[c["title"] for c in CHAPTERS]
    assert len(titles)==len(set(titles))
