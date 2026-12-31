import json
from pathlib import Path
from app.models.case import Case
from app.models.suspect import Suspect
from app.models.evidence import Evidence
from app.models.clue import Clue
from app.models.timeline_event import TimelineEvent
from app.models.contradiction import Contradiction
from app.models.witness_statement import WitnessStatement
class CaseLoader:
    def __init__(self, case_id):
        self.case_id = case_id
        self.file_path = Path("cases") / f"case_{case_id[-3:]}.json"  # / used to join them
        if not self.file_path.exists():
            raise FileNotFoundError("Case file not found")
        with self.file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        suspects = []
        for suspect_data in data["suspects"]:
            suspect = Suspect(
                suspect_data["suspect_id"],
                suspect_data["name"],
                suspect_data["age"],
                suspect_data["occupation"],
                suspect_data["description"],
                suspect_data["relationship_to_case"],
                suspect_data["statement"],
                suspect_data["alibi"],
                suspect_data["height"],
                suspect_data["hair_color"],
                suspect_data["eye_color"],
                suspect_data["build"],
                suspect_data["distinguishing_features"]
            )
            suspects.append(suspect)

        evidences = []
        for evidence_data in data["evidence"]:
            evidence = Evidence(
                evidence_data["evidence_id"],
                evidence_data["title"],
                evidence_data["evidence_type"],
                evidence_data["description"],
                evidence_data["location_found"],
                evidence_data["source"],
                evidence_data["content"],
                evidence_data["timestamp"]
            )
            evidences.append(evidence)

        clues = []
        for clue_data in data["clues"]:
            clue = Clue(
                clue_data["clue_id"],
                clue_data["title"],
                clue_data["description"],
                clue_data["source_evidence_id"],
                clue_data["discovery_condition"],
                clue_data["importance"]
            )
            clues.append(clue)

        timelines = []
        for timeline_data in data["timeline"]:
            timeline = TimelineEvent(
                timeline_data["event_id"],
                timeline_data["description"],
                timeline_data["date"],
                timeline_data["event_type"],
                timeline_data["location"],
                timeline_data["source_id"],
                timeline_data["source_type"],
                timeline_data["time"],
                timeline_data["related_person"],
                timeline_data["time_precision"]
            )
            timelines.append(timeline)

        statements = []
        for statement_data in data["witness_statements"]:
            statement = WitnessStatement(
                statement_data["statement_id"],
                statement_data["witness_id"],
                statement_data["content"],
                statement_data["date_given"],
                statement_data["location"],
                statement_data["statement_type"],
                statement_data["source"],
                statement_data["reliability"]
            )
            statements.append(statement)

        contradictions = []
        for contradiction_data in data["contradictions"]:
            contradiction = Contradiction(
                contradiction_data["contradiction_id"],
                contradiction_data["description"],
                contradiction_data["source_a_id"],
                contradiction_data["source_a_type"],
                contradiction_data["source_b_id"],
                contradiction_data["source_b_type"],
                contradiction_data["related_suspect_id"],
                contradiction_data["importance"]
            )
            contradictions.append(contradiction)

        self.case = Case(
            data["case_id"],
            data["title"],
            data["description"],
            data["max_supporting_items"],
            data["solution"],
            suspects,
            evidences,
            clues,
            timelines,
            contradictions,
            data["evidence_requirements"],
            statements
        )
    