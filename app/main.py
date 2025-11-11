from fastapi import FastAPI
from app.routers import api_router

app = FastAPI(title="Workout API", version="1.0.0")
app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, log_level="info", reload=True)