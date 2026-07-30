import logging

from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse

from usecases import IngestionRequest, IngestUsecase, SearchRequest, SearchUsecase
from utility import CustomResponse

app = FastAPI(default_response_class=CustomResponse)

logging.basicConfig(
    level=logging.WARN,  # This forces Python to stop ignoring DEBUG and INFO logs
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

@app.get("/health")
async def root():
    return JSONResponse(
        content={
            "message": "Server is running properly"
        },
        status_code=200
    )

@app.get("/favicon.ico")
async def favicon():
    pass

@app.post("/ingest")
async def ingest(payload: IngestionRequest, use_case: IngestUsecase = Depends(IngestUsecase)):
    return await use_case.execute(payload)

@app.post("/query")
async def query(payload: SearchRequest, use_case: SearchUsecase = Depends(SearchUsecase)):
    return await use_case.execute(payload)
