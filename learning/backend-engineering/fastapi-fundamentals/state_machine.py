allowed_transitions = {
    "PENDING_VENDOR_ACCEPTANCE":[
        "VENDOR_ACCEPTED",
        "REJECTED",
        "ORDER_EXPIRED",
        "CANCELLED_BY_BUYER",
        "READY_FOR_PICKUP",
        "DELIVERED"
    ]
}

class TransitionException(Exception):

    def transition_error():
        return "The transition is invalid"

# for transition in allowed_transitions:
#     print(transition)

def can_transition(current_status:str,new_status:str):
    for transition in allowed_transitions:
        if current_status == allowed_transitions.get(transition):
            return True
        return False
     
    pass

can_transition("PENDING_VENDOR_ACCEPTANCE","VENDOR_ACCEPTED")