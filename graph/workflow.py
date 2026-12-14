from langgraph.graph import StateGraph, START, END

from graph.state import State

from nodes.experience_node import categorize_experience
from nodes.skill_node import assess_skillset

from nodes.decision_nodes import (
    schedule_hr_interview,
    escalate_to_recruiter,
    reject_application
)

# CREATE STATE GRAPH
workflow = StateGraph(State)

# ADD NODES
workflow.add_node(
    "categorize_experience",
    categorize_experience
)

workflow.add_node(
    "assess_skillset",
    assess_skillset
)

workflow.add_node(
    "schedule_hr_interview",
    schedule_hr_interview
)

workflow.add_node(
    "escalate_to_recruiter",
    escalate_to_recruiter
)

workflow.add_node(
    "reject_application",
    reject_application
)

# CONDITIONAL ROUTING
def route_app(state: State) -> str:

    if state["skill_match"] == "Match":

        return "schedule_hr_interview"

    elif state["experience_level"] == "Senior-level":

        return "escalate_to_recruiter"

    else:

        return "reject_application"

# DEFINE EDGES

# START -> Experience Categorization
workflow.add_edge(
    START,
    "categorize_experience"
)

# Experience -> Skill Assessment
workflow.add_edge(
    "categorize_experience",
    "assess_skillset"
)

# Skill Assessment -> Conditional Routing
workflow.add_conditional_edges(
    "assess_skillset",
    route_app
)

# Final Nodes -> END
workflow.add_edge(
    "schedule_hr_interview",
    END
)

workflow.add_edge(
    "escalate_to_recruiter",
    END
)

workflow.add_edge(
    "reject_application",
    END
)

# COMPILE GRAPH
app = workflow.compile()

# RUN CANDIDATE SCREENING
def run_candidate_screening(application: str):

    initial_state = {
        "application": application,
        "experience_level": "",
        "skill_match": "",
        "response": ""
    }

    results = app.invoke(initial_state)

    return {
        "experience_level": results["experience_level"],
        "skill_match": results["skill_match"],
        "response": results["response"]
    }