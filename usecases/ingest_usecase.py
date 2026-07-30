import asyncio
import logging
from typing import Any

from pydantic import BaseModel

from usecases import BaseUsecase

logger  = logging.getLogger("Ingest")

class IngestionRequest(BaseModel):
    path: str | None = None
    url: str | None = None

class IngestionResponse(BaseModel):
    message: str = "Ingestion started"

class IngestUsecase(BaseUsecase[IngestionRequest, IngestionResponse]):
    async def _run(self, request: IngestionRequest, **kwargs: Any) -> IngestionResponse:
        self.logger.info("Hi")

        await asyncio.sleep(5)
        return IngestionResponse(
            message="Ingestion has started"
        )
