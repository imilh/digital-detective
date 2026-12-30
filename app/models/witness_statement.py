from datetime import datetime

class Witness_statement:
    def __init__(self, statement_id, witness_id, content, date_given, location, statement_type, source, reliability="Unknown"):
        if statement_id == None or statement_id == "":
            raise ValueError("Missing statement_id")
        self.statement_id = statement_id 
        if witness_id == None or witness_id == "":
            raise ValueError("Missing witness_id")
        self.witness_id = witness_id
        if content == None or content == "":
            raise ValueError("Missing content")
        self.content = content
        if date_given == None or date_given == "":
            raise ValueError("Missing date_given")
        try: 
            datetime.strptime(date_given,"%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid date_given format")
        self.date_given = date_given 
        if location == None or location == "":
            raise ValueError("Missing location")
        self.location = location
        if statement_type == None or statement_type == "":
            raise ValueError("Missing statement_type")
        self.statement_type = statement_type 
        if source == None or source == "":
            raise ValueError("Missing source")
        self.source = source
        if reliability not in ["Unknown", "High", "Medium", "Low"]:
            raise ValueError("Invalid reliability")
        self.reliability = reliability

    def __str__(self):
        return f"{self.statement_id}: {self.content}"