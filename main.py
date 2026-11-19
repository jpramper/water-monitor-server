# Copyright 2026 Juan Pablo Ramirez
# SPDX-License-Identifier: MIT

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def asdf():
    return {"message": "success"}
