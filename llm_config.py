from crewai import LLM

llm=LLM(
	model="ollama/qwen2.5:7b",
	base_url="http://localhost:11434"
)