class Clue:
    def __init__(self, clue_id, title, description, source_evidence_id, discovery_condition, importance):
        if clue_id == None or clue_id == "":
            raise ValueError("Missing clue_id")
        self.clue_id = clue_id
        if title == None or title == "":
            raise ValueError("Missing title")
        self.title = title
        if description == None or description == "":
            raise ValueError("Missing description")
        self.description = description
        if source_evidence_id == None or source_evidence_id == "":
            raise ValueError("Missing source_evidence_id")
        self.source_evidence_id = source_evidence_id
        if discovery_condition ==  None or discovery_condition == "":
            raise ValueError("Missing discovery_condition")
        self.discovery_condition = discovery_condition
        if importance == None or importance == "":
            raise ValueError("Missing importance")
        self.importance = importance 
    
    def __str__(self):
        return f"{self.clue_id}: {self.title}"