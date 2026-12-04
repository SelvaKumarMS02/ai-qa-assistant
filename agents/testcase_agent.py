
from crewai import Agent
from llm_config import llm

def create_testcase_agent():

	return Agent(
		role = "QA Test Designer",

		goal="""
		Create:
		-testcases
		-positive tests
		-negative tests
		-boundry tests
		""",


		backstory="""
		Expert QA lead with deep knowledge
		in testcase design techniques
		""",
		
		verbose = True
	)