from abc import ABC, abstractmethod
from groq import Groq
import os


class LLM(ABC):
    @abstractmethod
    def generate(self):
        pass


class GroqLLM(LLM):
    def __init__(self, question, chunks, model="qwen/qwen3-32b"):
        self.question = question
        self.chunks = chunks
        self.model = model
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def generate(self):
        context = "\n\n".join(self.chunks)

        prompt = f"""
            You are a helpful assistant. Answer the question using ONLY the context below.

            Context:
            {context}

            Question:
            {self.question}

            Answer:
"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2
        )

        return response.choices[0].message.content


class LLMFactory:

    @staticmethod
    def get_llm(type, **kwargs):
        if type == "groq":
            return GroqLLM(**kwargs)

        raise ValueError("Unsupported LLM type")


class LLMService:
    def __init__(self, type="groq", **kwargs):
        self.type = type
        self.kwargs = kwargs

    def generate(self):
        llm = LLMFactory.get_llm(self.type, **self.kwargs)
        return llm.generate()