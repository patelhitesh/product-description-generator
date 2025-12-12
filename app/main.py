from fastapi import FastAPI, Request
from uuid import uuid4
from app.logging_config import configure_logging, request_id_ctx
from app.api.routes_description import router as description_router

configure_logging()

app = FastAPI(title="Product Description Generator")

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    req_id = str(uuid4())
    request_id_ctx.set(req_id)

    response = None
    try:
        response = await call_next(request)
    except Exception as e:
        # catches unexpected server errors
        import logging
        logger = logging.getLogger("server")
        logger.error(f"Unhandled exception: {str(e)}")
        raise

    return response

app.include_router(description_router)
