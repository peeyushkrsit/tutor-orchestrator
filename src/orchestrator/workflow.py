import asyncio
from typing import Any
from .agents import ToolSelector, ParamExtractor, SchemaValidator, ToolAdapterManager, ResponseNormalizer, StateManager

class Orchestrator:
    def __init__(self):
        self.tool_selector = ToolSelector()
        self.param_extractor = ParamExtractor()
        self.validator = SchemaValidator()
        self.adapter_mgr = ToolAdapterManager()
        self.normalizer = ResponseNormalizer()
        self.state = StateManager()

    async def run(self, payload: dict) -> dict:
        # 1. Analyze / select
        candidates = self.tool_selector.select(payload)
        chosen = candidates[0]

        # 2. extract params
        params_result = await self.param_extractor.extract(chosen, payload)

        # 3. validate
        valid, diagnostics = self.validator.validate(chosen, params_result['params'])
        if not valid:
            return {"error": "validation_failed", "diagnostics": diagnostics}

        # 4. execute
        tool_resp = await self.adapter_mgr.call(chosen, params_result['params'])

        # 5. normalize
        normalized = self.normalizer.normalize(chosen, tool_resp)

        # 6. update state
        self.state.update(payload.get('session_id'), payload, chosen, params_result, normalized)

        return {
            "selected_tool": chosen,
            "request_payload": params_result['params'],
            "tool_response": tool_resp,
            "normalized_response": normalized,
            "diagnostics": diagnostics
        }
