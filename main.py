# Copyright 2026 Juan Pablo Ramirez
# SPDX-License-Identifier: MIT

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from config import load_devices, settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_devices(settings.DEVICE_NAMES_FILE)
    yield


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
async def post_distance(req: list[DistanceRequest]):
    for item in req:
        print(f"{item.device}-{item.sensor}: {item.distance}")
    
    return Response(status_code=status.HTTP_201_CREATED)
