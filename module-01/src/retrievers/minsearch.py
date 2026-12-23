from typing import Any

from langchain_core.callbacks import CallbackManagerForRetrieverRun
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever


class MinSearchRetriever(BaseRetriever):
    index: Any
    content_key: str = "content"
    num_results: int = 5

    def _get_relevant_documents(
        self, query: str, *, run_manager=CallbackManagerForRetrieverRun
    ) -> list[Document]:
        results = self.index.search(query=query, num_results=self.num_results)

        documents: list[Document] = [
            Document(
                page_content=result[self.content_key],
                metadata={
                    key: value
                    for key, value in result.items()
                    if key != self.content_key
                },
            )
            for result in results
        ]
        return documents
