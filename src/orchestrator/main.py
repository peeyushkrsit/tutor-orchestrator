# main.py (Corrected)

from fastapi import FastAPI
# FIX 1: Import the correct class from the correct file
from src.orchestrator.workflow import Orchestrator

app = FastAPI(title="Tutor Orchestrator")

@app.post("/orchestrate")
async def orchestrate(payload: dict):
    # FIX 2: Use the correct class name
    orchestrator = Orchestrator()
    # FIX 3: Call the correct method name (.run instead of .orchestrate)
    result = await orchestrator.run(payload)
    return result

@app.get("/")
def root():
    return {"message": "Tutor Orchestrator API is running"}