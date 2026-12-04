from crewai import Agent
from llm_config import llm

def create_playwright_agent():
	return Agent(
		role = "Playwright Automation Engineer",
	
		goal = """
		Generate maintainable playwright automation Scripts.
		""",

		backsory="""
		Senior SDET specialized in playwright automation,type script, UI Automation
		,API automation and testframework design
		""",

		verbose = True

	)
