from typing import Iterable

from minsearch import Index
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam


class RAGBase:
    def __init__(
        self,
        index: Index,
        llm_client: OpenAI,
        instructions: str,
        prompt_template: str,
        model: str = "gpt-5.6-luna",
    ):
        self.index = index
        self.llm_client = llm_client
        self.instructions = instructions
        self.prompt_template = prompt_template
        self.model = model

    def search(self, query: str, num_results: int = 5):
        search_results = self.index.search(query, num_results=num_results)
        return search_results

    def build_prompt(self, query: str, search_results: list[dict]):
        context = search_results
        prompt = self.prompt_template.format(question=query, context=context)

        return prompt

    def llm_call(self, prompt: str):
        message_history: Iterable[ChatCompletionMessageParam] = [
            {"role": "system", "content": self.instructions},
            {"role": "user", "content": prompt},
        ]

        response = self.llm_client.responses.create(
            model=self.model,
            input=message_history,
        )

        return response

    def rag(self, query: str):
        search_results = self.search(query)
        prompt = self.build_prompt(query, search_results)
        response = self.llm_call(prompt)

        return response
