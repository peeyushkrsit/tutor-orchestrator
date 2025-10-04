from orchestrator.workflow import Orchestrator
import pytest
import asyncio
@pytest.mark.asyncio
async def test_orchestrate_practice():
    orch = Orchestrator()
    payload = {'message': 'I need practice problems on derivatives', 'session_id': 's1'}
    res = await orch.run(payload)
    assert res['selected_tool']=='flashcard'
    assert res['request_payload']['subject']=='calculus'

def test_run_asyncio():
    asyncio.run(test_orchestrate_practice())
