class Suspect:
    def __init__(self, suspect_id, name, age, occupation, description, relationship_to_case, statement, alibi, height = None, hair_color = None, eye_color = None, build = None, distinguishing_features = None):
        if suspect_id == None or suspect_id == "":
            raise ValueError("Missing suspect_id")
        self.suspect_id = suspect_id
        if name == None or name == "":
            raise ValueError("Missing name")
        self.name = name
        if not age == None and (age <= 0 or age >= 110) :
            raise ValueError("Age Not Valid")
        self.age = age
        if occupation == None or occupation == "":
            raise ValueError("Missing occupation")
        self.occupation = occupation
        self.height = height
        self.hair_color = hair_color
        self.eye_color = eye_color
        self.build = build
        self.distinguishing_features = distinguishing_features
        if alibi == None or alibi == "":
            raise ValueError("Missing alibi")
        self.alibi = alibi
        if statement == None or statement == "":
            raise ValueError("Missing statement")
        self.statement = statement
        if description == None or description == "":
            raise ValueError("Missing description")
        self.description = description
        if not relationship_to_case :
            raise ValueError("Missing relationship_to_case")
        self.relationship_to_case = relationship_to_case
        
    def __str__(self):
        return f"Suspect {self.suspect_id}: {self.name}"
        