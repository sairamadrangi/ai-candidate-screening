from langchain_core.prompts import ChatPromptTemplate

from llm import llm
from graph.state import State

def categorize_experience(state: State):

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
                You are an HR assistant.

                Analyze the candidate's application and determine
                their experience level.

                Choose ONLY ONE of these options:

                Entry-level
                Mid-level
                Senior-level

                Return ONLY the selected option.
                """
            ),
            (
                "human",
                """
                Candidate Application:

                {application}
                """
            ),
        ]
    )

    chain = prompt | llm

    result = chain.invoke(
        {
            "application": state["application"]
        }
    )

    experience_level = result.content.strip()

    # Normalize LLM output
    if "senior" in experience_level.lower():

        experience_level = "Senior-level"

    elif "mid" in experience_level.lower():

        experience_level = "Mid-level"

    elif "entry" in experience_level.lower():

        experience_level = "Entry-level"

    else:

        experience_level = "Entry-level"

    return {
        "experience_level": experience_level
    }