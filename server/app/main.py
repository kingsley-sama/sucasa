#!/usr/bin/env python3
from fastapi import APIRouter, FastAPI

home_router = APIRouter()

@home_router.get('/', tags=['home'])
def main():
   return {
      "message": "hello world",
      "status": 200
   } 


import uvicorn

app = FastAPI()
app.include_router(home_router)

if __name__ == "__main__":
    uvicorn.run('main:app', host="127.0.0.1", port=8000, log_level='info')