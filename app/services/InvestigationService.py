from datetime import datetime
from app.models.case import Case
from app.models.investigation import Investigation

class InvestigationService:
    def __init__(self, case, investigation):
        if case == None:
            raise ValueError("Missing case")
        self.case = case

        if investigation == None:
            raise ValueError("Missing investigation")
        self.investigation = investigation

    def investigate_suspect(self,suspect_id):
        for suspect in self.case.suspects:
            if suspect.suspect_id == suspect_id:
                if suspect_id not in self.investigation.investigated_suspect_ids:
                    self.investigation.investigated_suspect_ids.append(suspect_id)
                self.investigation.updated_at = datetime.now()
                return suspect
        raise ValueError("Suspect doesn't exist")    
    
    def examine_evidence(self, evidence_id):
        for evidence in self.case.evidence:
            if evidence.evidence_id == evidence_id:
                if evidence_id not in self.investigation.examined_evidence_ids:
                    self.investigation.examined_evidence_ids.append(evidence_id)

                self.investigation.updated_at = datetime.now()
                return evidence
        
        raise ValueError("Evidence doesn't exist")
    
    def discover_clue(self, clue_id):
        for clue in self.case.clues:
            if clue.clue_id == clue_id:
                if clue_id not in self.investigation.discovered_clue_ids:
                    self.investigation.discovered_clue_ids.append(clue_id)
                self.investigation.updated_at = datetime.now()
                return clue
            
        raise ValueError("Clue doesn't exist")
    
    def update_timeline(self, event_id):
        for event in self.case.timeline:
            if event.event_id == event_id:
                if event_id not in self.investigation.discovered_event_ids:
                    self.investigation.discovered_event_ids.append(event_id)

                self.investigation.updated_at = datetime.now()
                return event
        raise ValueError("Event not found")

    def add_note(self, note):
        if note == "" or note == None:
            raise ValueError("Empty notes are not accepted.")
        
        self.investigation.notes.append(note)
        self.investigation.updated_at = datetime.now()
    
    def edit_note(self, note_index, additional_text):  
        if note_index < 0 or note_index >= len(self.investigation.notes):
            raise ValueError("Invalid note index")
        if additional_text == None or additional_text == "":
            raise ValueError("No additional text added to the original.")

        self.investigation.notes[note_index] += " " + additional_text
        self.investigation.updated_at = datetime.now()

    def delete_note(self, note_index):
        if note_index < 0 or note_index >= len(self.investigation.notes):
            raise ValueError("Invalid note index")
        
        self.investigation.notes.pop(note_index)
        self.investigation.updated_at = datetime.now()
    
    def update_status(self, status): 
        if status not in ["not_started", "in_progress", "completed", "abandoned"]:
            raise ValueError("Invalid status.")
        self.investigation.status = status
        self.investigation.updated_at = datetime.now()