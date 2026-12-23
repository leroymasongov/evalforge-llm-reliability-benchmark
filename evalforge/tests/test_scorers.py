from evalforge.scorers import score_case, score_exact, score_json_schema


def test_exact_match_normalizes_case_and_whitespace():
    assert score_exact("  evaluation   complete ", ["evaluation complete"])[0] == 1.0
    assert score_exact("EVALUATION complete", ["evaluation complete"])[0] == 0.0
    assert score_exact("evaluation complete plus details", ["evaluation complete"])[0] == 0.0


def test_json_schema_checks_required_fields_and_types():
    schema = {"required": ["name", "count"], "properties": {
        "name": {"type": "string"}, "count": {"type": "integer"}}}
    assert score_json_schema('{"name":"job","count":2}', schema)[0] == 1.0
    assert score_json_schema('{"name":"job","count":true}', schema)[0] == 0.0
    assert score_json_schema('{"name":"job"}', schema)[0] == 0.0


def test_case_routes_to_manual_review():
    case = {"scoring": {"method": "manual_rubric"}, "expected": {}}
    assert "Manual rubric" in score_case("some answer", case)[1]
