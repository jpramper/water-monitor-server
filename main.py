# Copyright 2026 Juan Pablo Ramirez
# SPDX-License-Identifier: MIT

from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Request, Response, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from config import load_devices, settings
from database import Base, Telemetry, engine, get_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_devices(settings.DEVICE_NAMES_FILE)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)


class DistanceRequest(BaseModel):
    device: str
    sensor: int
    distance: float


@app.get("/device-config-poll")
async def get_device_name(request: Request):
    client = request.client
    assert client is not None
    client_ip = client.host
    
    for device in settings.devices:
        if device.ip == client_ip:
            return JSONResponse(content={
                "device_name": device.name, 
                "sleep_duration": settings.SLEEP_DURATION
                })
    
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.post("/telemetry-upload")
async def post_distance(req: list[DistanceRequest], db: AsyncSession = Depends(get_db)):
    if len(req) > 0:
        print("Telemetry received:")
    for item in req:
        print(f"{item.device}-{item.sensor}: {item.distance}")

    for item in req:
        db.add(Telemetry(device=item.device, sensor=item.sensor, distance=item.distance))
    await db.commit()
    
    return Response(status_code=status.HTTP_201_CREATED)
