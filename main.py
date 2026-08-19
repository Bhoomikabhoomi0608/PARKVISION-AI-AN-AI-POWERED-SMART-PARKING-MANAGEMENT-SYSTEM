"""
ParkVision AI — FastAPI Backend Entry Point
"""
import asyncio
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from api import parking, vehicles, analytics, reports
from api.websocket import router as ws_router
from models.db import create_tables
from simulation.engine import SimulationEngine


simulation_engine: SimulationEngine | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup / shutdown lifecycle."""
    global simulation_engine

    # Ensure DB tables exist
    create_tables()

    # Seed synthetic data on first run
    from database.seed import seed_if_empty
    seed_if_empty()

    # Start background simulation loop
    simulation_engine = SimulationEngine()
    sim_task = asyncio.create_task(simulation_engine.run())

    print("✅ ParkVision AI backend started — simulation engine active")
    yield

    sim_task.cancel()
    try:
        await sim_task
    except asyncio.CancelledError:
        pass
    print("⛔ ParkVision AI backend stopped")


app = FastAPI(
    title="ParkVision AI",
    description="AI-Powered Smart Parking Management System",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount reports directory for file downloads
os.makedirs("../reports", exist_ok=True)
app.mount("/reports", StaticFiles(directory="../reports"), name="reports")

# Register routers
app.include_router(parking.router, prefix="/api/parking", tags=["Parking"])
app.include_router(vehicles.router, prefix="/api/vehicles", tags=["Vehicles"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])
app.include_router(reports.router, prefix="/api/reports", tags=["Reports"])
app.include_router(ws_router, tags=["WebSocket"])


@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "ParkVision AI", "version": "1.0.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
