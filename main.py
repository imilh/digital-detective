from app.data.case_loader import CaseLoader
from app.models.investigation import Investigation
from app.services.InvestigationService import InvestigationService
from app.models.case import Case
from pathlib import Path

print("==============================\n")
print("     DIGITAL DETECTIVE\n ")
print("==============================")
print("Available cases: ")
case_folder = Path("cases")
case_files = list(case_folder.glob("case_*.json"))
case_number = 1
for case in case_files:
    print(f"{case_number}- {case.name}")
    case_number += 1
print()
try:
    choice = int(input("Choose a case by number: "))
except ValueError:
    raise ValueError("Please enter a number.")

if choice < 1 or choice > len(case_files):
    raise ValueError("Invalid case number.")
selected_case = case_files[choice - 1]
case_id = f"CASE{selected_case.stem[-3:]}"
loader = CaseLoader(case_id)
case = loader.case
print(case)
investigation = Investigation(
    "INV001",        
    case.case_id,   
    "not_started",  
    []              
)
investigation_service = InvestigationService(case, investigation)
investigation_service.update_status("in_progress")
print()
print(f"Case loaded: {case.title}")
print(f"Investigation: {investigation.investigation_id}")
print(f"Status: {investigation.status}")


    
