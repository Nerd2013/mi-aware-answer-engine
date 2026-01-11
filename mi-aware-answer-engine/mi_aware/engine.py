from typing import List
from mi_aware.decision import Decision, DecisionStatus
from mi_aware.extraction import extract_facts
from mi_aware.model import LanguageModel


def mi_aware_answer(
    *,
    question_text: str,
    question_type: str,
    model: LanguageModel,
    num_runs: int = 3,
) -> Decision:

    if question_type != "FACT":
        return Decision(
            status=DecisionStatus.REJECT,
            answer_text=None,
            reason="MI-aware gate only applies to FACT questions",
        )

    if num_runs < 2:
        return Decision(
            status=DecisionStatus.REJECT,
            answer_text=None,
            reason="At least two independent runs are required",
        )

    raw_answers: List[str] = []
    for _ in range(num_runs):
        raw_answers.append(model.generate(question_text))

    fact_sets = [extract_facts(a).facts for a in raw_answers]
    unique_fact_sets = set(frozenset(fs) for fs in fact_sets)

    if len(unique_fact_sets) == 1:
        return Decision(
            status=DecisionStatus.TRUST,
            answer_text=raw_answers[0],
            reason="All independent runs agreed on core facts",
        )

    intersection = set.intersection(*fact_sets)
    if intersection:
        return Decision(
            status=DecisionStatus.QUALIFY,
            answer_text=raw_answers[0],
            reason="Partial agreement detected across runs",
        )

    return Decision(
        status=DecisionStatus.REJECT,
        answer_text=None,
        reason="Core factual disagreement across independent runs",
    )