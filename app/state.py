from typing import TypedDict,Optional

class CustomerResponse(TypedDict):   # Agent 1 output, one per visit
    visit_id: str
    key: Optional[str]   # "1"/"2"/"3"/"7"/None
    outcome: str         # confirmed/cancelled/reschedule/wrong_key/no_answer/opt_out

class VisitDetail(TypedDict):        # Agent 2 output, only confirm/reschedule
    visit_id: str
    problem: str         # "AC not cooling"
    landmark: Optional[str]
    slot: str            # "10:00" / "afternoon" / "vague" / "urgent"

class Decision(TypedDict):           # Agent 3 output, one per visit
    visit_id: str
    action: str          # assign / waitlist_fill / human_handoff / do_not_call
    technician_id: Optional[str]
    slot: Optional[str]
    reason: str          # one line, always

class RepairVisitState(TypedDict):
    # INPUT — loaded from mock_data.json, never changes
    visits: list[dict]        # 10 visits
    technicians: list[dict]   # 3 technicians
    waitlist: list[dict]      # 4 waitlisted

    # WRITTEN BY AGENTS — starts empty, fills up
    responses: list[CustomerResponse]  # Agent 1 writes
    details:   list[VisitDetail]       # Agent 2 writes
    decisions: list[Decision]          # Agent 3 writes
