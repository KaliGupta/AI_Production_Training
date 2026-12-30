from crewai import Process , Crew
from tasks.ai_tasks import create_task
from agents.ai_agent import (
    Generate_idea,
    Activity_Planner,
    Invitation_Writer,
    Quality_Checker)

event = input("Event name: ")
date = input("Event date: ")
audience = input("Target audience: ")

questions = {
    "event": event,
    "date": date,
    "audience": audience
}

task = create_task(questions)

crew = Crew(
    agents=[
        Generate_idea,
        Activity_Planner,
        Invitation_Writer,
        Quality_Checker
    ],
    tasks=task,
    process=Process.sequential,
    verbose=True
)

result = crew.kickoff()

print(result.raw)