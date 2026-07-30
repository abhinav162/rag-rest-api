from pydantic import BaseModel

from services.rag import RAG
from usecases import BaseUsecase

class SearchRequest(BaseModel):
    query: str | None = None

class SearchResponse(BaseModel):
    result: str | None = None

class SearchUsecase(BaseUsecase[SearchRequest, SearchResponse]):
    def __init__(self):
        self.rag_instance = RAG()

    async def _run(self, query: SearchRequest, **kwargs) -> SearchResponse:
        return await self.rag_instance.query(str(query))
