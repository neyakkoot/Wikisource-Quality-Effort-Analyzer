from wikisource_effort import analyze_revision


def test_green_status_never_adds_points():
    unchanged = "தமிழ் விக்கிமூலம்"
    assert analyze_revision(unchanged, unchanged).candidate_score == 0
    assert analyze_revision(unchanged, unchanged, status_changed_to_green=True).candidate_score == 0


def test_tamil_join_candidate_is_detected():
    result = analyze_revision("அவர் கள் வீட்டிற்குச் சென்றார்", "அவர்கள் வீட்டிற்குச் சென்றார்")
    assert result.joined_word_candidates >= 1
    assert result.candidate_score >= 5


def test_whitespace_only_change_gets_zero():
    result = analyze_revision("தமிழ் மொழி", "தமிழ்  மொழி")
    assert result.whitespace_only_changes is True
    assert result.candidate_score == 0


def test_reverted_revision_gets_zero():
    result = analyze_revision("அவர் கள்", "அவர்கள்", reverted=True)
    assert result.reverted is True
    assert result.candidate_score == 0


def test_non_string_input_raises():
    try:
        analyze_revision(None, "தமிழ்")  # type: ignore[arg-type]
    except TypeError:
        return
    raise AssertionError("TypeError was not raised")
