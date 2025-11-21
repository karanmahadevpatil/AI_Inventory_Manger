# micro_agents.py
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    groq_api_key=groq_key,
    model="llama-3.3-70b-versatile"
)

class Agent:
    def __init__(self, role, goal):
        self.role = role
        self.goal = goal

    def run(self, prompt):
        full_prompt = f"""
Role: {self.role}
Goal: {self.goal}

User Input:
{prompt}

Your response MUST be ONLY valid JSON with no extra text.
"""
        return llm.invoke(full_prompt).content


stock_agent = Agent("Stock Analyst", "Analyze the inventory and return structured results.")
update_agent = Agent("Stock Update Manager", "Update the quantities.")
predict_agent = Agent("Shortage Predictor", "Predict items that may run out soon.")
reorder_agent = Agent("Reorder Advisor", "Provide reorder suggestions.")
billing_agent = Agent("Billing Assistant", "Generate customer bills.")
