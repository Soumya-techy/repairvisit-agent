from app.state import RepairVisitState,CustomerResponse

def classify(key,detail_text=""):
    if detail_text and "do not call" in detail_text.lower():
        return "opt out"
    if key ==None:
        return "No response"
    return {"1": "confirmed", "2": "cancelled", "3": "reschedule"}.get(key, "wrong_key")

def calling_agent(state:RepairVisitState):
    response:list[CustomerResponse]=[]
    for visit in state['visits']:
        visit_id=visit["id"]
        key=visit["simulated_input"].get("key")
        outcome=classify(key=key,detail_text=visit["simulated_input"].get("detail_text",""))
        response.append({
            "visit_id":visit_id,
            "key":key,
            "outcome":outcome
        })
    return {"responses":response}