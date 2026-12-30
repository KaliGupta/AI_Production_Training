from crewai import Agent
from config.settings import llm

quiz_creator_agent = Agent(
    role="Quiz Creator Agent",
    goal="Genrate the quiz according to the study planner",
    backstory="You are an quiz genrator , who create meaningful questions.",
    llm = llm,
    verbose=True,
    allow_delegation=False
)