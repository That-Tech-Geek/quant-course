from course_content import CHAPTERS

def test_curriculum_is_complete_and_nonempty():
    assert len(CHAPTERS) == 16
    assert all(c["title"] and c["formula"] and c["visual"] and len(c["narration"].split()) > 80 for c in CHAPTERS)

def test_expected_research_topics_are_present():
    text = " ".join(c["narration"].lower() for c in CHAPTERS)
    for term in ["black", "heston", "merton", "bates", "hawkes", "wasserstein", "purged", "hunter", "guard", "nifty", "dupire"]:
        assert term in text

def test_no_duplicate_chapter_titles():
    titles=[c["title"] for c in CHAPTERS]
    assert len(titles)==len(set(titles))


def test_every_declared_visual_can_be_constructed():
    from manim import Mobject
    from quant_finance_masterclass import diagram

    visual_kinds = {chapter["visual"] for chapter in CHAPTERS}
    for kind in sorted(visual_kinds):
        result = diagram(kind)
        assert isinstance(result, Mobject), f"Visual {kind!r} did not return a Manim object"


def test_chapter_renderer_splits_narration_without_losing_content():
    from render import sentences

    for chapter in CHAPTERS:
        chunks = sentences(chapter["narration"])
        assert chunks
        assert all(len(chunk.split()) <= 90 for chunk in chunks)
        assert " ".join(chunks).replace("  ", " ") == " ".join(chapter["narration"].split())
