from graph.workflow import run_candidate_screening

if __name__ == "__main__":

    print("=" * 60)
    print("       AI CANDIDATE SCREENING SYSTEM")
    print("=" * 60)

    application = input(
        "\nEnter candidate application:\n"
    )

    if not application.strip():

        print("\nPlease enter a valid application.")

    else:

        result = run_candidate_screening(application)

        print("\n" + "=" * 60)
        print("SCREENING RESULT")
        print("=" * 60)

        print(
            f"\nExperience Level : "
            f"{result['experience_level']}"
        )

        print(
            f"Skill Match      : "
            f"{result['skill_match']}"
        )

        print(
            f"\nDecision:\n"
            f"{result['response']}"
        )

        print("\n" + "=" * 60)
