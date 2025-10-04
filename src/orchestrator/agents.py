# NOTE: This file contains small, easily testable stubs to demonstrate flow.
import asyncio

class ToolSelector:
    def __init__(self):
        self.map = {
            'practice': 'flashcard',
            'notes': 'note_maker',
            'explain': 'concept_explainer'
        }

    def select(self, payload):
        msg = payload.get('message','').lower()
        if 'practice' in msg or 'problem' in msg or 'question' in msg or 'homework' in msg:
            return ['flashcard']

            return ['flashcard']
        if 'note' in msg or 'notes' in msg:
            return ['note_maker']
        return ['concept_explainer']

class ParamExtractor:
    async def extract(self, tool_name, payload):
        # naive extraction for demo
        msg = payload.get('message','')
        result = {'params': {}}
        if tool_name == 'flashcard':
            result['params'] = {
                'topic': 'derivatives' if 'derivative' in msg or 'derivatives' in msg else 'general',
                'subject': 'calculus',
                'difficulty': 'beginner',
                'num_questions': 5
            }
        elif tool_name == 'note_maker':
            result['params'] = {
                'topic': 'water cycle' if 'water cycle' in msg else 'topic',
                'note_taking_style': 'bullet_points'
            }
        else:
            result['params'] = {'topic': msg[:30]}
        await asyncio.sleep(0)
        return result

class SchemaValidator:
    def validate(self, tool_name, params):
        # simplistic validation
        diagnostics = []
        if 'topic' not in params:
            diagnostics.append('topic missing')
        return (len(diagnostics)==0, diagnostics)

class ToolAdapterManager:
    async def call(self, tool_name, params):
        # Simulated tool calls
        await asyncio.sleep(0.1)
        if tool_name == 'flashcard':
            return {'questions': [
                {'q': 'What is derivative of x^2?', 'a': '2x', 'explanation': 'Power rule'}
            ]}
        if tool_name == 'note_maker':
            return {'notes': ['Point 1', 'Point 2', '...']}
        return {'explanation': 'This is a concept explanation.'}

class ResponseNormalizer:
    def normalize(self, tool_name, response):
        if 'questions' in response:
            return {'type': 'quiz', 'items': response['questions']}
        if 'notes' in response:
            return {'type': 'notes', 'items': response['notes']}
        return {'type': 'explanation', 'items': [response.get('explanation')]}

class StateManager:
    def __init__(self):
        self.sessions = {}
    def update(self, session_id, payload, chosen, params_result, normalized):
        if not session_id:
            return
        self.sessions.setdefault(session_id, {})
        self.sessions[session_id].update({
            'last_message': payload.get('message'),
            'last_tool': chosen,
            'last_params': params_result,
            'last_response': normalized
        })
