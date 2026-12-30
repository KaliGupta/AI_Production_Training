from crewai import Agent
from config.settings import llm

study_planner_agent = Agent(
    role="Study planner Agent",
    goal="Make a study plan for the praticular topic",
    backstory="You are an expert in making proper study plan , so the learner get the best output",
    llm=llm,
    verbose=True,
    allow_delegation=False
)