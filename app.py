import time
from fastapi import FastAPI
from pydantic import BaseModel

from router import decide_model
from models import run_small_model, run_large_model
from logger import log_req
from classifier import classify_prompt

app=FastAPI()

class InputText(BaseModel):
    text:str

@app.post("/generate")
async def input_token(data: InputText):
    start_time=time.time()
    model=classify_prompt(data.text)
    try:
        if model=="cheap_model":
            response=run_small_model(data.text)
        else:
            response=run_large_model(data.text)
    except Exception:
        response=run_small_model(data.text)
        model="cheap model fallback"
    lat=time.time()-start_time
    log_req(data.text,lat,model)
    return {
        "model_selected":model,
        "latency_seconds":round(lat,2),
        "response":response
  
        }