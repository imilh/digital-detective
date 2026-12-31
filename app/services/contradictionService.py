from app.models.case import Case
from app.models.investigation import Investigation
from datetime import datetime

class ContradictionService:
    def __init__(self, case, investigation):
        if case == None:
            raise ValueError("Missing case")
        self.case = case
        
        if investigation == None:
            raise ValueError("Missing investigation")
        self.investigation = investigation

    def find_contradiction(self, source_a_id, source_a_type, source_b_id, source_b_type):
        for contradiction in self.case.contradiction:
            if ((source_a_id == contradiction.source_a_id and 
                source_a_type == contradiction.source_a_type and 
                source_b_id == contradiction.source_b_id and
                source_b_type == contradiction.source_b_type
                )or
                (source_a_id == contradiction.source_b_id and
                source_a_type == contradiction.source_b_type and
                source_b_id == contradiction.source_a_id and
                source_b_type == contradiction.source_a_type)
                ): 
                    if contradiction.contradiction_id not in self.investigation.identified_contradiction_ids:
                        self.investigation.identified_contradiction_ids.append(
                        contradiction.contradiction_id
                    )
                    self.investigation.updated_at = datetime.now()
                    return contradiction
            
        raise ValueError("No contradiction found")