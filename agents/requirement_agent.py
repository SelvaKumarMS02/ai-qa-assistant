from crewai import Agent
from llm_config import llm

def create_requirement_agent():
	return Agent(
		role="Requirement Analyst",
		goal="""
		Analyze requirements and identify:
		-Functional Requirements
		-Business rules
		-Asssumptions
		-Risks
		""",

		backstory="""
		Senior BA and QA Lead with expertise in insurance applications.
		""",
		verbose=True
	)
