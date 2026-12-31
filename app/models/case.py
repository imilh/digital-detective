class Case :
    def __init__(self, case_id, title, description, max_supporting_items, solution, suspects = None , evidence = None , clues = None, timeline = None , contradictions = None, evidence_requirements = None, witness_statements = None):
        if title == None or title == "":
            raise ValueError("Missing title")
        self.title = title
        if case_id == None or case_id == "":
            raise ValueError("Missing case_id")
        self.case_id = case_id
        if description == None or description == "":
            raise ValueError("Missing description")
        self.description = description
        if max_supporting_items <= 0:
            raise ValueError("Missing max_supporting_items")
        self.max_supporting_items = max_supporting_items
        if solution == None or solution == "":
            raise ValueError("Missing solution")
        self.solution = solution
        if evidence == None:
            evidence = []
        self.evidence = evidence
        if suspects == None:
            suspects = []
        self.suspects = suspects
        if clues == None:
            clues = []
        self.clues = clues
        if timeline == None:
            timeline = []
        self.timeline = timeline
        if contradictions == None:
            contradictions = []
        self.contradictions = contradictions 
        if evidence_requirements == None:
            evidence_requirements = []
        self.evidence_requirements = evidence_requirements
        if witness_statements == None:
            witness_statements = []
        self.witness_statements = witness_statements
        
    def __str__(self):
        return f"{self.case_id}: {self.title}"
    ...
