from crewai import Task
from agents.ai_agent import (Activity_Planner , Invitation_Writer , Generate_idea , Quality_Checker)

def create_task(Topic):

   idea_genrate_task = Task(
     description=f"""
        Convert the following user question into detailed information.

        User question:
        {Topic}

        STRICT TASK GENERATION RULES:
        1. Suggest only one simple event theme based on the user input.
        2. Idea should be valid and only related to event.
        3. Generate the idea in a professional manner.
        """,
        expected_output="Generate detailed event information using event name, date, and audience.",
        agent=Generate_idea
    )
   activity_planner_task = Task(
      description="""
        Read the event details from idea generation task and create suitable activities.

        STRICT TASK GENERATION RULES:
        1. Schedule the event activity with proper timing.
        2. Ensure a proper plan.
        3. Provide a complete list of all activities.
        4. Create four suitable activities for the event.
        """,
        expected_output="Create four activities for the event.",
        agent=Activity_Planner
    )


   invitation_writer_task = Task(
     description="""
     Write the invitation for the event.

        STRICT TASK GENERATION RULES:
        1. Read the event details carefully.
        2. Generate the invitation accordingly.
        3. Keep it short, crisp, and eye-catching.
        4. Add visual descriptions of the event.
        5. Make the card fancy and attractive.
        6. Use ONLY the date provided by the user. Do NOT change or assume any date.
        """,
        expected_output="Write a friendly invitation using the event details.",
        agent=Invitation_Writer
    
   )

   quality_checker_task = Task(
     description="""
        Review the invitation card of the event.

        STRICT TASK GENERATION RULES:
        1. Check the theme of the card.
        2. Validate the activities.
        3. Check the date of the event.
        4. Mention any missing details.
        5. Use ONLY the date provided by the user. Do NOT change or assume any date.
        """,
        expected_output="Verify theme, activities, date, and list missing details.",
        agent=Quality_Checker,
    
   )

   return[
     idea_genrate_task,
     activity_planner_task,
     invitation_writer_task,
     quality_checker_task
   ]