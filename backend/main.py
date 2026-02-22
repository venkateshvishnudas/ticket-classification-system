from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from services import classify_tickets
from models import UploadCSVResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload-csv/", response_model=UploadCSVResponse)
async def upload_csv(file: UploadFile = File(...)):
    contents = await file.read()
    tickets = classify_tickets(contents.decode("utf-8"))
    return {"classified_tickets": tickets}
