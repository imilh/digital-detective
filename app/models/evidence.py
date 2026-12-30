class Evidence:
    def __init__(self, evidence_id, title, evidence_type, description, location_found, source, content, timestamp = None ):
        if evidence_id == None or evidence_id == "":
            raise ValueError("Missing evidence_id")
        self.evidence_id = evidence_id
        if title == None or title == "":
            raise ValueError("Missing title")
        self.title = title
        if evidence_type == None or evidence_type == "":
            raise ValueError("Missing evidence_type")
        self.evidence_type = evidence_type
        if description == None or description == "":
            raise ValueError("Missing description")
        self.description = description
        if location_found == None or location_found == "":
            raise ValueError("Missing location_found")
        self.location_found = location_found
        if source == None or source == "":
            raise ValueError("Missing source")
        self.source = source
        if content == None or content == "":
            raise ValueError("Missing content")  
        self.content = content
        self.timestamp = timestamp    
    
    def __str__(self):
        return f"{self.evidence_id}--{self.title} \n Type: {self.evidence_type} \n Location: {self.location_found} \n Source: {self.source} \n Content: {self.content}" 
        
        
        