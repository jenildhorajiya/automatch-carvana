"""Run: uvicorn main:app --reload --port 8001"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from agent import SYSTEM_PROMPT, local_explanation, run_agent
from engine import monthly_payment, search_inventory

load_dotenv(Path(__file__).parent / '.env')
ROOT = Path(__file__).parent
app = FastAPI(title='AutoMatch Lab', version='1.0')
app.mount('/static', StaticFiles(directory=ROOT / 'static'), name='static')

class Preferences(BaseModel):
    max_price: int = Field(26000, ge=10000, le=100000)
    body: Literal['Any', 'SUV', 'Sedan', 'Hatchback'] = 'SUV'
    min_mpg: int = Field(28, ge=0, le=80)
    priority: Literal['fuel', 'space', 'value'] = 'fuel'
    down_payment: int = Field(3000, ge=0, le=100000)
    apr: float = Field(7.5, ge=0, le=36)
    months: Literal[36, 48, 60, 72] = 60
    notes: str = Field('I commute 35 miles daily and want affordable monthly payments.', max_length=600)

@app.get('/')
def home():
    return FileResponse(ROOT / 'static' / 'index.html')

@app.get('/api/health')
def health():
    return {'status': 'ok', 'ai_configured': bool(os.getenv('OPENAI_API_KEY')),
            'model': os.getenv('OPENAI_MODEL', 'gpt-4.1-mini') if os.getenv('OPENAI_API_KEY') else None,
            'inventory': 'synthetic local demonstration'}

@app.get('/api/prompt')
def prompt():
    return {'system_prompt': SYSTEM_PROMPT}

@app.post('/api/analyze')
def analyze(payload: Preferences):
    prefs = payload.model_dump()
    cars, total = search_inventory(payload.max_price, payload.body, payload.min_mpg, payload.priority)
    for car in cars:
        car['monthly_payment'] = monthly_payment(car['price'], payload.down_payment, payload.apr, payload.months)
    trace = []
    error = None
    if os.getenv('OPENAI_API_KEY'):
        try:
            note, trace = run_agent(prefs, cars)
            mode = 'ai'
        except Exception as exc:
            mode = 'preview'
            note = local_explanation(cars, prefs)
            error = f'AI mode unavailable ({type(exc).__name__}). Showing deterministic preview instead.'
    else:
        mode = 'preview'
        note = local_explanation(cars, prefs)
    return {
        'mode': mode, 'explanation': note, 'matches': total, 'vehicles': cars,
        'trace': trace, 'error': error,
        'disclaimer': 'Synthetic inventory only. Prices/specs and payments are illustrative; payments exclude taxes, fees, and insurance.'
    }
