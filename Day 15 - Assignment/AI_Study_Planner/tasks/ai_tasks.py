from crewai import Task
from agents.Topic_Explainer_agent import topic_genrator
from agents.Study_Planner_agent import study_planner_agent
from agents.Quiz_Creator_agent import quiz_creator_agent

def create_tasks(Topic):

    genrate_task = Task(
        description=f"""
     Convert the following user question into detailed information

     User question:
     {Topic}

     STRICT Task GENERATION RULES:

     1.Genrate the content only related to python topic.
     2.First understand the topic.
     3.Find the revelant information.
     4.Genrate the response in detail

     """,

    expected_output=(
        "Only required information about python topic"
    ),
    agent = topic_genrator
    )

    study_planner_task = Task(
        description=f"""
     Review the information of python topic from genrate task agent

     STRICT Study planner RULES:

     1.The topic information must related to python.
     2.Only the technical sound words are permitted.
     3.Read the information carefully.
     4.Make a detailed plan for study.
     5.So the learner will clear the quiz easily.
     6.Also think like a human perspective like include me time , family time 
     outdoor games , proper meal time , meditation .
     7.Make a study plan day wise and off for sunday.
    
     """,
     expected_output="Full Study plan for leraner",
     agent = study_planner_agent,
     context=[genrate_task]
    )

    quiz_creator_task = Task(
        description=f"""
     Review the study planner from study planner agent

     STRICT QUIZ CREATOR TASK:

     1.Read the study planner covered topic.
     2.According to that genrate the relevant questions for quiz.
     3.qusetions are in mcq form.
     4.there are four choice for each question and they are related to only python.
     5.Learner can choice one option at a time.
     6.Move to next question.
    """,
    expected_output="Make a quiz for python learner",
    agent=quiz_creator_agent,
    context=[study_planner_task]
    )

    return [
        genrate_task,
        study_planner_task,
        quiz_creator_task
    ]