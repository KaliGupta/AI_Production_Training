from crewai import Agent
from config.settings import llm

Generate_idea = Agent(
    role="Idea genrator",
    goal="suggest one simple event theme based on the user input",
    backstory="You are an idea genrator agent which can give a event theme.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

Activity_Planner = Agent(
    role="Activity Planner",
    goal="Create four suitable activities for that event.",
    backstory="You are an event activity planner who create the relevant activty for that event.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

Invitation_Writer = Agent(
    role="Invitation Writer",
    goal="Write a short freindly invitation using the event details.",
    backstory="You are an invitation writer who write the invitation in well mannered",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

Quality_Checker = Agent(
    role="Quality Checker",
    goal="Check whether the theme, activities, date, and invitation are present list any missing details.",
    backstory="You are an quality checker who check the quality of the invitation card.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)
