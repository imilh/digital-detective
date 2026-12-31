from app.models.investigation import Investigation
from app.services.saveService import SaveService


def test_save_investigation():
    investigation = Investigation(
        "INV001",
        "CASE001",
        "in_progress",
        ["SUSPECT001"]
    )

    service = SaveService()

    file_path = service.save_investigation(investigation)

    assert file_path.exists()
    def test_load_investigation():
        investigation = Investigation(
        "INV002",
        "CASE001",
        "in_progress",
        ["SUSPECT001"]
        )

        service = SaveService()

        service.save_investigation(investigation)

        loaded_investigation = service.load_investigation("INV002")

        assert loaded_investigation.investigation_id == "INV002"
        assert loaded_investigation.case_id == "CASE001"
        assert loaded_investigation.status == "in_progress"
        assert loaded_investigation.investigated_suspect_ids == ["SUSPECT001"]