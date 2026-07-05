from fastapi import FastAPI

app = FastAPI(title="ATS Resume Checker API")


@app.get("/")
def read_root():
    return {"message": "API is running"}
