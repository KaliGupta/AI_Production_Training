from crewai import Process , Crew

from agents.Topic_Explainer_agent import topic_genrator
from agents.Study_Planner_agent import study_planner_agent
from agents.Quiz_Creator_agent import quiz_creator_agent

from tasks.ai_tasks import create_tasks

question = input("Ask your topic: ")

tasks = create_tasks(question)

crew = Crew(
    agents=[
        topic_genrator,
        study_planner_agent,
        quiz_creator_agent
    ],
    tasks=tasks,
    process=Process.sequential,
    verbose=True
)

result = crew.kickoff()

print(result.raw)
