from crewai import Agent

def create_requirement_agent():
	return Agent(
		role="Requirement Analyst",
		goal="""
		Analyze requirements and identify:
		-Functional REquirements
		-
