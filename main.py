from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"data": {"name": "Yogesh", "age": 24}}

@app.get("/about")
def about():
    return {"role": "Software Engineer", "company": "TechCorp"}