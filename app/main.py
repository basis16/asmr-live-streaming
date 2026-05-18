from pathlib import Path

import psycopg  # noqa: F401  # kept for compatibility with the FastAPI scaffold
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.data import get_stream, list_streams

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="ASMR Live Streaming")

# Disable CORS. Do not remove this for full-stack development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    streams = list_streams()
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "streams": streams,
            "active_count": sum(1 for s in streams if s.is_live),
        },
    )


@app.get("/watch/{stream_id}", response_class=HTMLResponse)
async def watch(request: Request, stream_id: str):
    stream = get_stream(stream_id)
    if stream is None:
        raise HTTPException(status_code=404, detail="Stream tidak ditemukan")
    others = [s for s in list_streams() if s.id != stream.id]
    return templates.TemplateResponse(
        request,
        "watch.html",
        {
            "stream": stream,
            "others": others,
        },
    )


@app.get("/api/streams")
async def api_streams():
    return {"streams": [s.to_dict() for s in list_streams()]}


@app.get("/api/streams/{stream_id}")
async def api_stream(stream_id: str):
    stream = get_stream(stream_id)
    if stream is None:
        raise HTTPException(status_code=404, detail="Stream tidak ditemukan")
    return stream.to_dict()
