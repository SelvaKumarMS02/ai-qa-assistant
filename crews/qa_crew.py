#importing details from Crewai
from crewai import Crew
from crewai import Task


#Importing from Agent
from agents.requirement_agent import create_requirement_agent
from agents.testcase_agent import create_testcase_agent
from agents.playwright_agent import create_playwright_agent
from llm_config import llm

def run_qa_crew(requirement):
	
	#Create Description
	requirement_agent = create_requirement_agent()
	testcase_agent = create_testcase_agent()
	#playwright_agent = create_playwright_agent()
	
	
	
	#Create Tasks
	requirement_task = Task(
		
		description = f"""
		Analyze requirement:

		{requirement}
	
		Generate:

		Functional Requirements
		Business Rules
		Risks
		Assumptions
		""",

		expected_output="""
		Structured requirement analysis.
		""",
	
		agent=requirement_agent
	)


	testcase_task = Task(
		
		description = """
		Generate:
		
		Test Scenarions
		Positive Cases
		Negative Cases
		Boundary Cases
		Return JSON format.
		""",

		expected_output="""
		Detailed test cases.
		""",

		agent=testcase_agent
	)

	#playwright_test = Task(
		
	#	description="""
	#	Generate Playwright automation scripts
	#	for generated testcases.
	#	""",

	#	expected_output="""
	#	Playwright typescript code.
	#	""",
		
	#	agent=playwright_agent
	#)

	#Create Crew
	crew = Crew(
		
		agents=[
			requirement_agent,
			testcase_agent,
			#playwright_agent
		],

		tasks=[
			requirement_task,
			testcase_task,
			#playwright_task
		],

		verbose=True
	)

	#Run Crew	
	result=crew.kickoff()
	
	return result

