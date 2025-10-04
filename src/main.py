from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from orchestrator.workflow import Orchestrator

app = FastAPI(title="Tutor Orchestrator")
orch = Orchestrator()

class OrchestrateRequest(BaseModel):
    session_id: str | None = None
    user_info: dict | None = None
    chat_history: list | None = []
    message: str

@app.post('/orchestrate')
async def orchestrate(req: OrchestrateRequest):
    try:
        result = await orch.run(req.dict())
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/health')
async def health():
    return {"status": "ok"}
