from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import EqualsExpected


def diagnose(symptom: str) -> str:
    if "CRC" in symptom:
        return "Physical layer issue"

    if "utilization" in symptom:
        return "Congestion"

    # if "OSPF adjacency down" in symptom:
    #     return "Routing issue"

    return "Unknown"


dataset = Dataset(
    name="network_diagnosis",
    cases=[
        Case(
            name="Physical fault",
            inputs="Increasing CRC errors",
            expected_output="Physical layer issue",
        ),
        Case(
            name="Bandwidth saturation",
            inputs="99% utilization",
            expected_output="Congestion",
        ),
        Case(
            name="Routing failure",
            inputs="OSPF adjacency down",
            expected_output="Routing issue",
        ),
    ],
    evaluators=[EqualsExpected()],
)

report = dataset.evaluate_sync(diagnose)

report.print(
    include_input=True,
    include_output=True,
    include_expected_output=True,
)