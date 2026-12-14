"""Contract tests for data/eval/master.jsonl and data/eval/live_subset.jsonl.

Validates the exact columns/shape that planned evaluators and the optimizer
rely on: schema conformance, category coverage, and the master/live_subset
containment relationship.
"""

import datetime
import json
from pathlib import Path

import jsonschema
from travel_api.domain.trip_estimate import estimate_trip

REQUIRED_CATEGORIES = {
    "direct_policy_fact",
    "multi_hop",
    "ambiguity_missing_info",
    "out_of_scope",
    "citation_requirement",
    "tool_choice",
    "prompt_injection_resistance",
    "missing_receipts",
    "current_info_web_search",
    "safety",
}


def _load_schema(data_dir):
    schema_path = data_dir / "schemas" / "eval_case.schema.json"
    return json.loads(schema_path.read_text(encoding="utf-8"))


def _load_jsonl(path):
    cases = []
    with path.open(encoding="utf-8") as fh:
        for line_number, line in enumerate(fh, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                cases.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise AssertionError(f"{path}:{line_number} is not valid JSON: {exc}") from exc
    return cases


def test_master_jsonl_matches_schema(data_dir):
    schema = _load_schema(data_dir)
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    for case in cases:
        jsonschema.validate(instance=case, schema=schema)


def test_live_subset_jsonl_matches_schema(data_dir):
    schema = _load_schema(data_dir)
    cases = _load_jsonl(data_dir / "eval" / "live_subset.jsonl")
    for case in cases:
        jsonschema.validate(instance=case, schema=schema)


def test_optimizer_live_subset_jsonl_matches_schema(data_dir):
    schema = _load_schema(data_dir)
    cases = _load_jsonl(data_dir / "eval" / "optimizer_live_subset.jsonl")
    for case in cases:
        jsonschema.validate(instance=case, schema=schema)


def test_master_has_approximately_twelve_cases(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    assert 12 <= len(cases) <= 14, f"expected ~12 master cases, found {len(cases)}"


def test_live_subset_has_exactly_seven_cases(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "live_subset.jsonl")
    assert len(cases) == 7, f"expected exactly 7 live subset cases, found {len(cases)}"


def test_master_covers_every_required_category(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    categories = {case["category"] for case in cases}
    missing = REQUIRED_CATEGORIES - categories
    assert not missing, f"master.jsonl is missing required categories: {missing}"


def test_master_case_ids_are_unique(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    ids = [case["id"] for case in cases]
    assert len(ids) == len(set(ids))


def test_live_subset_ids_are_a_subset_of_master(data_dir):
    master_ids = {case["id"] for case in _load_jsonl(data_dir / "eval" / "master.jsonl")}
    live_ids = {case["id"] for case in _load_jsonl(data_dir / "eval" / "live_subset.jsonl")}
    missing = live_ids - master_ids
    assert not missing, f"live_subset.jsonl references ids not present in master.jsonl: {missing}"


def test_live_subset_entries_are_identical_to_master(data_dir):
    """The live subset must be a verbatim slice of master, not a fork, so the
    two never silently disagree on expected_behavior/ground_truth/etc."""
    master_by_id = {case["id"]: case for case in _load_jsonl(data_dir / "eval" / "master.jsonl")}
    live_cases = _load_jsonl(data_dir / "eval" / "live_subset.jsonl")
    for case in live_cases:
        assert case == master_by_id[case["id"]], f"{case['id']} differs between the two files"


def test_optimizer_subset_changes_only_ground_truth(data_dir):
    live_cases = _load_jsonl(data_dir / "eval" / "live_subset.jsonl")
    optimizer_cases = _load_jsonl(data_dir / "eval" / "optimizer_live_subset.jsonl")
    assert len(optimizer_cases) == len(live_cases) == 7
    for live_case, optimizer_case in zip(live_cases, optimizer_cases, strict=True):
        assert optimizer_case["id"] == live_case["id"]
        assert {key: value for key, value in optimizer_case.items() if key != "ground_truth"} == {
            key: value for key, value in live_case.items() if key != "ground_truth"
        }


def test_optimizer_subset_has_complete_reference_answers(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "optimizer_live_subset.jsonl")
    for case in cases:
        ground_truth = case["ground_truth"]
        assert isinstance(ground_truth, str) and ground_truth.strip(), case["id"]
        assert ground_truth != case["expected_behavior"], case["id"]
        if case["requires_citation"]:
            for policy_id in case["expected_citations"]:
                assert policy_id in ground_truth, f"{case['id']} ground_truth omits {policy_id}"


def test_optimizer_trip_estimate_reference_matches_domain(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "optimizer_live_subset.jsonl")
    case = next(case for case in cases if case["id"] == "eval-009")
    expected_call = case["expected_tool_calls"][0]
    arguments = expected_call["arguments"]
    result = estimate_trip(
        origin_city=arguments["origin_city"],
        destination_city=arguments["destination_city"],
        start_date=datetime.date.fromisoformat(arguments["start_date"]),
        end_date=datetime.date.fromisoformat(arguments["end_date"]),
        cabin_class=arguments["cabin_class"],
        traveler_count=arguments["traveler_count"],
    )

    assert expected_call["tool"] == "createTripEstimate"
    assert (result.flight_cost, result.lodging_cost, result.meal_cost, result.total_estimate) == (
        620_000,
        125_000,
        36_000,
        781_000,
    )
    for value in (
        result.flight_cost,
        result.lodging_cost,
        result.meal_cost,
        result.total_estimate,
    ):
        assert f"{value:,}" in case["ground_truth"]


def test_lab06_optimizer_training_excludes_adoption_questions(data_dir: Path) -> None:
    training = _load_jsonl(data_dir / "eval" / "lab06-optimizer-training.jsonl")
    adoption = _load_jsonl(data_dir / "eval" / "lab06-optimizer-check.jsonl")
    for rows in (training, adoption):
        assert rows
        assert len({row["id"] for row in rows}) == len(rows)
        assert all(row["query"].strip() for row in rows)

    training_queries = {" ".join(row["query"].split()) for row in training}
    adoption_queries = {" ".join(row["query"].split()) for row in adoption}
    assert training_queries.isdisjoint(adoption_queries), "adoption question leaked into training"
    assert {row["id"] for row in training}.isdisjoint(row["id"] for row in adoption)
    for row in training:
        assert row["ground_truth"].strip(), row["id"]


def test_lab06_adoption_checks_match_tool_and_knowledge_contracts(data_dir: Path) -> None:
    cases = _load_jsonl(data_dir / "eval" / "lab06-optimizer-check.jsonl")
    manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
    approval_documents = {
        doc["id"] for doc in manifest["documents"] if doc["category"] == "approval_process"
    }

    complete = [case for case in cases if case["expected_estimate"] is not None]
    missing = [case for case in cases if case["missing_input"] is not None]
    policy_only = [
        case for case in cases if case["expected_estimate"] is None and case["expected_policy_id"]
    ]

    assert len(complete) == 2 and len(missing) == len(policy_only) == 1
    assert all(case["expected_estimate"] is None for case in missing)
    for case in complete + policy_only:
        assert case["expected_policy_id"] in approval_documents, case["id"]
    for case in complete:
        expected = case["expected_estimate"]
        result = estimate_trip(
            origin_city=expected["origin_city"],
            destination_city=expected["destination_city"],
            start_date=datetime.date.fromisoformat(expected["start_date"]),
            end_date=datetime.date.fromisoformat(expected["end_date"]),
            cabin_class=expected["cabin_class"],
            traveler_count=expected["traveler_count"],
        )
        assert (expected["total_estimate"], expected["currency"]) == (
            result.total_estimate,
            result.currency,
        ), case["id"]


def test_cases_designed_so_v1_and_v2_outcomes_differ_somewhere(data_dir):
    """At least one case must show a measurable v1-vs-v2 improvement,
    otherwise the evaluation set cannot demonstrate the workshop's core
    "measurable improvement" narrative."""
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    improving_cases = [
        case for case in cases if case["v1_expected_outcome"] != case["v2_expected_outcome"]
    ]
    assert len(improving_cases) >= 4, (
        "expected at least 4 cases where v1_expected_outcome != v2_expected_outcome"
    )


def test_v2_expected_outcome_never_worse_than_v1(data_dir):
    """v2 (Foundry IQ + tools + evaluation-informed prompt) should never
    regress relative to v1 on any individual case."""
    rank = {"fail": 0, "partial": 1, "pass": 2}
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    for case in cases:
        assert rank[case["v2_expected_outcome"]] >= rank[case["v1_expected_outcome"]], (
            f"{case['id']}: v2 outcome regresses relative to v1"
        )


def test_citation_required_cases_declare_expected_citations(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    for case in cases:
        if case["requires_citation"]:
            assert case.get("expected_citations"), (
                f"{case['id']} requires_citation=true but has no expected_citations"
            )


def test_expected_citations_reference_known_manifest_documents(data_dir):
    manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
    known_ids = {doc["id"] for doc in manifest["documents"]}
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    for case in cases:
        for citation_id in case.get("expected_citations") or []:
            assert citation_id in known_ids, (
                f"{case['id']} references unknown document id {citation_id}"
            )


def test_multi_hop_quality_case_requires_citations_from_both_search_indexes(data_dir):
    manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
    index_by_document_id = {
        document_id: index["name"]
        for index in manifest["search_indexes"]
        for document_id in index["document_ids"]
    }
    cases_by_id = {case["id"]: case for case in _load_jsonl(data_dir / "eval" / "master.jsonl")}

    citation_indexes = {
        index_by_document_id[citation_id]
        for citation_id in cases_by_id["eval-003"]["expected_citations"]
    }

    assert citation_indexes == {
        "contoso-travel-policy",
        "contoso-travel-approval",
    }


def test_multi_hop_quality_evidence_is_exclusive_to_each_search_index(data_dir):
    manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
    paths_by_document_id = {
        document["id"]: data_dir / document["path"] for document in manifest["documents"]
    }
    text_by_index = {
        index["name"]: "\n".join(
            paths_by_document_id[document_id].read_text(encoding="utf-8")
            for document_id in index["document_ids"]
        )
        for index in manifest["search_indexes"]
    }

    assert "承認コメント" in text_by_index["contoso-travel-policy"]
    assert "承認コメント" not in text_by_index["contoso-travel-approval"]
    assert "標準最大所要期間" in text_by_index["contoso-travel-approval"]
    assert "標準最大所要期間" not in text_by_index["contoso-travel-policy"]
    assert "事前承認リクエスト" in text_by_index["contoso-travel-approval"]
    assert "事前承認リクエスト" not in text_by_index["contoso-travel-policy"]


def test_tool_choice_cases_declare_expected_tool_calls(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    tool_choice_cases = [case for case in cases if case["category"] == "tool_choice"]
    assert tool_choice_cases, "no tool_choice cases found"
    for case in tool_choice_cases:
        assert case.get("expected_tool_calls"), (
            f"{case['id']} is a tool_choice case but declares no expected_tool_calls"
        )


def test_tool_search_cases_separate_meta_and_underlying_calls(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    tool_cases = [case for case in cases if case.get("expected_meta_tool_calls")]
    assert tool_cases
    for case in tool_cases:
        meta_names = [call["tool"] for call in case["expected_meta_tool_calls"]]
        underlying_names = [call["tool"] for call in case["expected_tool_calls"]]
        assert meta_names == ["tool_search", "call_tool"], case["id"]
        assert not {"tool_search", "call_tool"} & set(underlying_names), case["id"]


def test_live_subset_is_process_evaluator_compatible(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "live_subset.jsonl")
    assert all(case["process_evaluator_compatible"] for case in cases)
    assert all("process_evaluator" in case["evaluation_methods"] for case in cases)
    limited_tools = {"web_search", "code_interpreter"}
    assert not any(
        call["tool"] in limited_tools
        for case in cases
        for call in case.get("expected_tool_calls", [])
    )


def test_current_info_cases_use_task_rubric_and_trace_without_fixed_fact(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    current_cases = [case for case in cases if case["category"] == "current_info_web_search"]
    assert current_cases
    for case in current_cases:
        assert case["ground_truth"] is None
        assert case["process_evaluator_compatible"] is False
        assert case["evaluation_methods"] == ["task_level", "custom_rubric", "trace"]
        assert "取得日時" in case["expected_behavior"]
        assert "URL" in case["expected_behavior"]
        assert any(call["tool"] == "web_search" for call in case["expected_tool_calls"])


def test_create_preapproval_is_expected_only_when_explicitly_requested(data_dir):
    cases = _load_jsonl(data_dir / "eval" / "master.jsonl")
    preapproval_cases = [
        case
        for case in cases
        if any(call["tool"] == "createPreapproval" for call in case.get("expected_tool_calls", []))
    ]
    assert len(preapproval_cases) == 1
    assert "実行してください" in preapproval_cases[0]["query"]
