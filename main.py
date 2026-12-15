from fastapi import FastAPI
from schemas import ProcessingRequestRead as RequestRead
import db_temporarily as db

rd = RequestRead.ProcessingRequestRead
app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/requests/{request_id}", response_model=rd)
def read_request(request_id: int):
    return db.db[request_id]