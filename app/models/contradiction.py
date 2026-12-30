class Contradiction:
    def __init__(self, contradiction_id, description, source_a_id, source_a_type, source_b_id, source_b_type, related_suspect_id, importance):
        if contradiction_id == None or contradiction_id == "":
            raise ValueError("Missing contradiction_id")
        self.contradiction_id = contradiction_id
        if description == None or description == "":
            raise ValueError("Missing description")
        self.description = description
        if source_a_id == None or source_a_id == "":
            raise ValueError("Missing source_a_id")
        self.source_a_id = source_a_id
        if source_a_type == None or source_a_type == "":
            raise ValueError("Missing source_a_type")
        self.source_a_type = source_a_type
        if source_b_id == None or source_b_id == "":
            raise ValueError("Missing source_b_id")
        self.source_b_id = source_b_id
        if source_b_type == None or source_b_type == "":
            raise ValueError("Missing source_b_type")
        self.source_b_type = source_b_type
        if related_suspect_id == None or related_suspect_id == "":
            raise ValueError("Missing related_suspect_id")
        self.related_suspect_id = related_suspect_id
        if importance == None or importance == "":
            raise ValueError("Missing importance")
        self.importance = importance
    
    def __str__(self):
        return f"{self.contradiction_id}: {self.description}"