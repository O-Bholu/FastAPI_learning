from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

#adding more route
@app.get("/about")
def about():
    return {
        "framework": "FastAPI",
        "language": "Python"
    }