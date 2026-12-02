from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status" : "running", "service" : "containerized-web-app"}

@app.get("/health")
def health_check():
    return {"status" : "healthy"}