import json
from pathlib import Path
from app.models.investigation import Investigation

class SaveService:
    def __init__(self):
        self.save_folder = Path("saves")
        self.save_folder.mkdir(exist_ok=True)

    def save_investigation(self, investigation):
        data = {
            "investigation_id": investigation.investigation_id,
            "case_id": investigation.case_id,
            "status": investigation.status,
            "investigated_suspect_ids": investigation.investigated_suspect_ids,
            "discovered_clue_ids": investigation.discovered_clue_ids,
            "discovered_event_ids": investigation.discovered_event_ids,
            "identified_contradiction_ids": investigation.identified_contradiction_ids,
            "notes": investigation.notes,
            "accusation_history": investigation.accusation_history,
            "examined_evidence_ids": investigation.examined_evidence_ids,
            "created_at": investigation.created_at.isoformat(),  # converting datetime into a string
            "updated_at": investigation.updated_at.isoformat()
        }
        file_path = self.save_folder / f"{investigation.investigation_id}.json"
        with file_path.open("w" , encoding="utf-8") as file:
            json.dump(data, file, indent=4)  # dump takes python data and writes it as a JSON into a file
        return file_path