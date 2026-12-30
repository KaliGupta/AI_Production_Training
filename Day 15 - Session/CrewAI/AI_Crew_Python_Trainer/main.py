from agents.tutor_agent import python_tutor
from tasks.tutor_task import create_tutor_task
from crewai import Crew , Process


def main():

    print("====================\n")
    print(" AI Python Tutor  ")
    print("\n====================")

    topic = input(
        "Enter python topic: "
    ).strip()

    if not topic:
        print("Please enter a valid topic")
        return

    tutor_task = create_tutor_task(topic)

    python_crew = Crew(
        agents=[python_tutor],
        tasks=[tutor_task],
        process=Process.sequential,
        verbose=True
    )

    try:
        result = python_crew.kickoff()

        print("\n =============AI Response==============\n")
        print(result.raw)

    except Exception as error:
        print(
            "Unable to genrate the lesson:",
            type(error).__name__
        )

if __name__ == "__main__":
    main()

