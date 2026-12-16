from fastapi import FastAPI
from schemas.ProcessingRequestRead import ReqRead
import db_temporarily as db

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/requests/{request_id}", response_model=ReqRead)
def read_request(request_id: int):
    return db.db[request_id]


#@app.put("/requests/{request_id}", response_model=ReqRead)
