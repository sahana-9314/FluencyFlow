import os
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from models import Action
from simulator import FluencyEnv

app = FastAPI(title="FluencyFlow Clinician API")
env = FluencyEnv()

# Ensure static folder exists for the UI
if not os.path.exists("static"): 
    os.makedirs("static")

app.mount("/ui", StaticFiles(directory="static"), name="static")

# Initial "Clipboard" memory for the UI to prevent 'undefined'
app.state.last_obs = {
    "speech_status": "READY",
    "physical_tension": "LOW",
    "fluency_rate": 0.0
}

@app.get("/")
async def index(): 
    return FileResponse('static/index.html')

@app.post("/reset")
async def reset(task_id: str = "easy_intro"): 
    obs = env.reset(task_id)
    app.state.last_obs = obs # Update memory
    return obs

@app.post("/step")
async def step(action: Action):
    # Process the step
    obs, reward, done = env.step(action.dict())
    app.state.last_obs = obs # Update memory for the UI
    return {"observation": obs, "reward": reward, "done": done}

@app.get("/state")
async def state():
    # This dictionary MUST match the names in your index.html script
    return {
        "current_anxiety": env.anxiety,
        "steps": env.step_count,
        "last_status": app.state.last_obs.get("speech_status"),
        "tension": app.state.last_obs.get("physical_tension"),
        "fluency_rate": app.state.last_obs.get("fluency_rate")
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)