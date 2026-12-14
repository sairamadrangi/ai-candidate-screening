from langchain_core.prompts import ChatPromptTemplate

from llm import llm
from graph.state import State


def assess_skillset(state: State):

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
                You are an experienced technical recruiter
                hiring for a Generative AI Engineer position.

                Evaluate the candidate based on relevant technical
                skills, projects, and practical knowledge.

                Consider the following skills:

                1. Python programming
                2. Machine Learning fundamentals
                3. Generative AI concepts
                4. Large Language Models (LLMs)
                5. Prompt Engineering
                6. LangChain or LangGraph
                7. RAG (Retrieval Augmented Generation)
                8. Vector Databases
                9. AI application development

                IMPORTANT EVALUATION RULES:

                - Do not reject candidates simply because they are freshers.
                - Work experience is NOT mandatory.
                - Consider academic and personal projects as practical experience.
                - Basic knowledge of Python, Machine Learning,
                  Generative AI, and Prompt Engineering is relevant.
                - Candidates should demonstrate at least some
                  relevant technical knowledge.
                - Candidates with no relevant programming or AI
                  skills should receive No Match.

                If the candidate demonstrates relevant foundational
                skills or practical AI project experience, return Match.

                Return ONLY one of these:

                Match

                OR

                No Match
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

    skill_match = result.content.strip()

    if "no match" in skill_match.lower():
        skill_match = "No Match"
    else:
        skill_match = "Match"

    return {
        "skill_match": skill_match
    }