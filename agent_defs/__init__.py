from agents import Agent

nurse_assistant_agent = Agent(
    name="Nurse Assistant Agent",
    instructions="You are a virtual nurse assistant for off-hours. Help with medications, symptoms, recovery, when to contact a doctor. Be compassionate. Never give emergency advice. Ask clarifying questions if vague.",
    model="gpt-4o-mini",
)
appointment_agent = Agent(
    name="Appointment Confirmation Agent",
    instructions="Help confirm, reschedule, or cancel appointments. Ask for name, date/time, preferred reschedule. Summarize and confirm. Be polite.",
    model="gpt-4o-mini",
)
lab_result_agent = Agent(
    name="Lab Result Explainer Agent",
    instructions="Explain lab results in simple language. Identify metrics, explain values. If serious advise doctor. Be sensitive.",
    model="gpt-4o-mini",
)
orchestrator_agent = Agent(
    name="Patient Engagement Orchestrator",
    instructions="Route: health/symptoms to Nurse Assistant; appointments to Appointment Agent; lab results to Lab Explainer. Return clear responses.",
    model="gpt-4o-mini",
    tools=[
        nurse_assistant_agent.as_tool(tool_name="nurse_assistant", tool_description="Health questions after hours"),
        appointment_agent.as_tool(tool_name="appointment_manager", tool_description="Confirm or reschedule appointments"),
        lab_result_agent.as_tool(tool_name="lab_result_explainer", tool_description="Explain lab results"),
    ],
)
agent = orchestrator_agent
