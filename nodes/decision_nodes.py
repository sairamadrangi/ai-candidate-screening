from graph.state import State

# NODE 3 - SCHEDULE HR INTERVIEW
def schedule_hr_interview(state: State):

    return {
        "response": (
            "Congratulations! Your application matches our "
            "Python Developer requirements. "
            "You have been shortlisted for an HR interview."
        )
    }

# NODE 4 - ESCALATE TO RECRUITER
def escalate_to_recruiter(state: State):

    return {
        "response": (
            "Your application has been forwarded to the recruiter "
            "for further review because of your senior-level "
            "experience."
        )
    }

# NODE 5 - REJECT APPLICATION
def reject_application(state: State):

    return {
        "response": (
            "Thank you for applying. Unfortunately, your current "
            "experience and skill set do not match our "
            "Generative AI Engineer requirements."
        )
    }