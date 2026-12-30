from datetime import datetime
class Investigation: 
    def __init__(self,investigation_id, case_id, status,investigated_suspect_ids,discovered_clue_ids=None, discovered_event_ids=None, identified_contradiction_ids=None, notes=None, accusation_history=None, examined_evidence_ids = None):
        if investigation_id == None or investigation_id == "":
            raise ValueError("Missing investigation_id")
        self.investigation_id = investigation_id
        if case_id == None or case_id == "":
            raise ValueError("Missing case_id")
        self.case_id = case_id
        if investigated_suspect_ids == None :
            investigated_suspect_ids = []
        self.investigated_suspect_ids = investigated_suspect_ids
        if discovered_clue_ids == None :
            discovered_clue_ids = []
        self.discovered_clue_ids = discovered_clue_ids
        if discovered_event_ids == None :
            discovered_event_ids = []
        self.discovered_event_ids = discovered_event_ids
        if identified_contradiction_ids == None :
            identified_contradiction_ids = []
        self.identified_contradiction_ids = identified_contradiction_ids
        if notes == None :
            notes = []
        self.notes = notes
        if accusation_history == None:
            accusation_history = []
        self.accusation_history = accusation_history
        if status not in ["not_started", "in_progress", "completed", "abandoned"]:
            raise ValueError("Invalid status")
        self.status = status
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
        if examined_evidence_ids == None :
            examined_evidence_ids = []
        self.examined_evidence_ids = examined_evidence_ids

    def __str__(self):
        return f"Investigation {self.investigation_id} - Case {self.case_id}"
