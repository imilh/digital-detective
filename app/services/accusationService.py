from datetime import datetime
from app.models.case import Case
from app.models.investigation import Investigation

class AccusationService:
    def __init__(self, case, investigation):
        if case == None:
            raise ValueError("Missing case")
        self.case = case
                
        if investigation == None:
            raise ValueError("Missing investigation")
        self.investigation = investigation

    def make_accusation(self, suspect_id, supporting_items):
        suspect_exists = False
        for suspect in self.case.suspects:
            if suspect.suspect_id == suspect_id:
                suspect_exists = True
                break

        if not suspect_exists:
            raise ValueError("Suspect doesn't exist")
        
        if len(supporting_items) != len(set(supporting_items)):
            raise ValueError("Duplicate supporting items are not allowed")
        if len(supporting_items) > self.case.max_supporting_items:
            raise ValueError("Too many supporting items")
        relevant_items = 0
        for item in supporting_items:
            if item in self.case.evidence_requirements:
                relevant_items += 1
        if suspect_id == self.case.solution:
            if relevant_items > 1:
                result = "Correct suspect with sufficient evidence"
            else:
                result = "Correct suspect but insufficient evidence"
        else:
            result = "Incorrect suspect"

        self.investigation.accusation_history.append({
            "suspect_id": suspect_id,
            "supporting_items": supporting_items,
            "result": result
        })
        self.investigation.updated_at = datetime.now()
        return result