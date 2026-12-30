from datetime import datetime
class TimelineEvent:
    def __init__(self, event_id, description, date, event_type, location, source_id, source_type, time = None, related_person = None, time_precision = "unknown"):
        if event_id == None or event_id == "":
            raise ValueError("Missing event_id")
        self.event_id = event_id
        if description == None or description == "":
            raise ValueError("Missing description")
        self.description = description
        if date == None or date == "":
            raise ValueError("Missing date")
        
        try:
            datetime.strptime(date, "%Y-%m-%d")  #strptime() -> string parse time
        except ValueError:
            raise ValueError("Invalid date format")
        self.date = date
        if event_type == None or event_type == "":
            raise ValueError("Missing event_type")
        self.event_type = event_type
        if location == None or location == "":
            raise ValueError("Missing location")
        self.location = location
        if source_id == None or source_id == "":
            raise ValueError("Missing source_id")
        self.source_id = source_id
        if source_type == None or source_type == "":
            raise ValueError("Missing source_type")
        self.source_type = source_type
        if time is not None:
            try:
                datetime.strptime(time, "%H:%M")
            except ValueError:
                raise ValueError("Invalid time format")
        self.time = time
        if time_precision not in ["exact", "approximate", "unknown"]:
            raise ValueError("Invalid time_precision")
        self.time_precision = time_precision
        self.related_person = related_person
        
    def __str__(self):
        return f"{self.event_id}: {self.description}"