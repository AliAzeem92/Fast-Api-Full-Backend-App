from fastapi import FastAPI
from database import engine, Base
from routers import auth, users, items

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Backend", version="1.0.0")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(items.router)

@app.get("/", tags=["Root"])
def root():
    return {"message": "FastAPI Backend is running"}
