from app.data.case_loader import CaseLoader
from app.models.investigation import Investigation
from app.services.accusationService import AccusationService
import pytest


def create_service():
    loader = CaseLoader("CASE001")
    case = loader.case

    investigation = Investigation(
        "INV001",
        case.case_id,
        "in_progress",
        []
    )

    service = AccusationService(case, investigation)

    return service, investigation


def test_correct_accusation_with_sufficient_evidence():
    service, investigation = create_service()

    result = service.make_accusation(
        "SUSPECT003",
        ["EVID001", "EVID009"]
    )

    assert result == "Correct suspect with sufficient evidence"


def test_correct_accusation_with_insufficient_evidence():
    service, investigation = create_service()

    result = service.make_accusation(
        "SUSPECT003",
        ["EVID001"]
    )

    assert result == "Correct suspect but insufficient evidence"


def test_wrong_suspect():
    service, investigation = create_service()

    result = service.make_accusation(
        "SUSPECT001",
        ["EVID001", "EVID009"]
    )

    assert result == "Incorrect suspect"


def test_too_many_supporting_items():
    service, investigation = create_service()

    supporting_items = [
        "EVID001", "EVID002", "EVID003", "EVID004",
        "EVID005", "EVID006", "EVID007", "EVID008",
        "EVID009", "EVID010", "EVID011"
    ]

    with pytest.raises(ValueError):
        service.make_accusation(
            "SUSPECT003",
            supporting_items
        )


def test_duplicate_supporting_items():
    service, investigation = create_service()

    with pytest.raises(ValueError):
        service.make_accusation(
            "SUSPECT003",
            ["EVID001", "EVID001"]
        )