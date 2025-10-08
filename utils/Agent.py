from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv


class Agent:
    def __init__(self, medical_report=None, role=None, extra_info=None):
        load_dotenv()
        self.medical_report = medical_report
        self.role = role
        self.extra_info = extra_info
        self.prompt_template = self.create_prompt_template()

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env file.")

        self.model = ChatGroq(
            api_key=api_key,
            model="llama-3.3-70b-versatile",
            temperature=0.0
        )

    def create_prompt_template(self):
        if self.role == "MultidisciplinaryTeam":  # means multiple expert or has expertise in multiple field
