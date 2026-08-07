# 🚀 Day 01 - FastAPI Introduction

> Welcome to **Day 01** of my **FastAPI Learning Journey**.
> Today, I learned the fundamentals of FastAPI, created my first API, and understood how a FastAPI application works.

---

## 📚 Topics Covered

- ✅ What is an API?
- ✅ What is FastAPI?
- ✅ Why use FastAPI?
- ✅ Features of FastAPI
- ✅ FastAPI Architecture
- ✅ Installing FastAPI
- ✅ Installing Uvicorn
- ✅ Creating the First FastAPI Application
- ✅ Running the FastAPI Server
- ✅ Understanding Routes
- ✅ GET Request
- ✅ JSON Response
- ✅ Swagger UI (`/docs`)
- ✅ ReDoc (`/redoc`)

---

## 🛠️ Technologies Used

- Python 3.x
- FastAPI
- Uvicorn

---

## 📁 Project Structure

```
Day-01_FastAPI_Introduction/
│
├── main.py
├── requirements.txt
├── README.md
└── notes.md
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone <your-repository-url>
```

Move to the project folder

```bash
cd Day-01_FastAPI_Introduction
```

Create Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies

```bash
pip install fastapi uvicorn
```

---

## ▶️ Run the Application

```bash
uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

## 📌 API Endpoints

### Home

**GET /**

Response

```json
{
    "message": "Welcome to My Portfolio"
}
```

---

### Profile

**GET /profile**

Response

```json
{
    "name": "Bholu Yadav",
    "role": "Software Developer",
    "skills": [
        "Python",
        "FastAPI",
        "Java",
        "React"
    ]
}
```

---

### Contact

**GET /contact**

Response

```json
{
    "email": "your-email@example.com",
    "github": "https://github.com/yourusername"
}
```

---

## 📖 API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## 💻 Code Example

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to My Portfolio"
    }
```

---

## 📚 What I Learned

- Difference between API and Web Application
- Introduction to FastAPI
- How FastAPI works
- Creating API endpoints
- Running FastAPI with Uvicorn
- Understanding JSON responses
- Testing APIs using Swagger UI
- Basic project structure

---

## 🎯 Interview Questions Practiced

- What is FastAPI?
- Why FastAPI?
- Why is FastAPI fast?
- What is Uvicorn?
- What is Swagger UI?
- What is ReDoc?
- What is a REST API?
- What is JSON?

---


🚀 FastAPI Learning - Day 01
Topic: Practice Challenge (Solved)

1. What is an API?

Before learning FastAPI, understand API.

API stands for Application Programming Interface.

It acts like a messenger between two applications.

Real-Life Example

Imagine you're in a restaurant.

👨 Customer → You
🍽️ Waiter → API
👨‍🍳 Kitchen → Server

Flow:

Customer
    │
    ▼
 Waiter (API)
    │
    ▼
 Kitchen (Server)
    │
    ▼
 Waiter
    │
    ▼
 Customer

The customer doesn't go into the kitchen. The waiter carries the request and returns the response.

Similarly:

Frontend sends a request.
API receives it.
Backend processes it.
API returns the result.




2. What is FastAPI?

FastAPI is a modern Python web framework used to build REST APIs.

It is designed to be:

Fast
Easy to learn
Easy to write
High performance
Production-ready

FastAPI is built on:

Starlette → Handles web requests.
Pydantic → Validates data.

Think of it like this:

    FastAPI
        /
 Starlette        Pydantic
(Web Framework) (Validation)




3. Why FastAPI?

Suppose you're building:

Student Management System
Banking App
E-commerce Website
AI Chatbot
Resume Parser

You need a backend that can:

Receive requests
Validate data
Store information
Return responses

FastAPI helps you do all of this efficiently.


4. Why is FastAPI Popular?

Here are some key reasons:

🚀 Very Fast

It supports asynchronous programming, allowing it to handle many requests at the same time.

✅ Automatic Validation

No need to manually check if incoming data is correct.

📚 Automatic Documentation

Swagger UI is generated automatically.

✨ Less Code

Type hints reduce boilerplate.

🔒 Secure

Supports JWT, OAuth2, and other security mechanisms.

🤖 Great for AI

Works well with:

LangChain
OpenAI
Gemini
Hugging Face
Ollama
5. FastAPI Architecture
Browser / React App
        │
        ▼
      FastAPI
        │
 ┌──────┴─────────┐
 │                                          │
Database                        AI Model



6. Installing FastAPI
   Create a project
   mkdir FastAPI-Learning
   cd FastAPI-Learning

Create a virtual environment:

python -m venv .venv

Activate it.

Windows

.venv\Scripts\activate

Linux/Mac

source .venv/bin/activate

Install FastAPI:

pip install fastapi

Install Uvicorn:

pip install uvicorn

Or install both together:

pip install fastapi uvicorn



8. Create Your First FastAPI App

Create main.py

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI"
    }




9. Understanding Every Line
Import
from fastapi import FastAPI

Imports the FastAPI class.

Create Application
app = FastAPI()

Creates the FastAPI application.

Everything starts from this object.

Route
@app.get("/")

This is called a decorator.

It means:

"When someone sends a GET request to /, run the function below."

Function
def home():

Runs when someone visits:

http://127.0.0.1:8000/
Response
return {
    "message":"Welcome to FastAPI"
}

FastAPI automatically converts the Python dictionary into JSON:

{
  "message": "Welcome to FastAPI"
}




10. Run the Server
uvicorn main:app --reload
What does this mean?

main

main.py

app

app = FastAPI()

--reload

Automatically restarts the server when you save changes.



11. Open the Browser

Visit:

http://127.0.0.1:8000/

You should see:

{
    "message":"Welcome to FastAPI"
}
12. Swagger UI

Open:

http://127.0.0.1:8000/docs

This opens Swagger UI.

Here you can:

Test APIs
Read documentation
Send requests
View responses

No Postman required for simple testing.



13. ReDoc

Open:

http://127.0.0.1:8000/redoc

This is another automatically generated documentation page.


14. Add Another Endpoint
    from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/about")
def about():
    return {
        "framework": "FastAPI",
        "language": "Python"
    }

Now visit:

http://127.0.0.1:8000/about

Output:

{
  "framework": "FastAPI",
  "language": "Python"
}
15. Multiple APIs Example
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Home Page"}

@app.get("/about")
def about():
    return {"message": "About Page"}

@app.get("/contact")
def contact():
    return {"email": "contact@example.com"}

Available URLs:

/
/about
/contact


16. Interview Questions
Q1. What is FastAPI?

Answer:
FastAPI is a modern Python framework for building high-performance REST APIs. It is built on Starlette for web functionality and Pydantic for data validation. It supports asynchronous programming, automatic API documentation, and type-based validation, making it suitable for scalable backend and AI applications.

Q2. Why FastAPI?

Answer:
I choose FastAPI because it offers excellent performance, automatic validation, interactive documentation, and asynchronous support. It reduces development time while keeping the code clean and maintainable.

Q3. Why is FastAPI fast?

Answer:
FastAPI is fast because it uses the ASGI standard and supports asynchronous programming with async and await. It is built on Starlette and optimized for handling multiple concurrent requests efficiently.


17. Practice Challenge
    Build a Simple Portfolio API

Requirements:

Create three endpoints.

Endpoint 1
/

Return:

{
    "message":"Welcome to My Portfolio"
}
Endpoint 2
/profile

Return:

{
"name":"Bholu Yadav",
"role":"Software Developer",
"skills":["Python","FastAPI","Java","React"]
}
Endpoint 3
/contact

Return:

{
"email":"bholu@example.com",
"github":"https://github.com/yourusername"
}
✅ Challenge Solution
from fastapi import FastAPI

app = FastAPI(
    title="Portfolio API",
    description="Simple FastAPI Portfolio Project",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to My Portfolio"
    }

@app.get("/profile")
def profile():
    return {
        "name": "Bholu Yadav",
        "role": "Software Developer",
        "skills": [
            "Python",
            "FastAPI",
            "Java",
            "React"
        ]
    }

@app.get("/contact")
def contact():
    return {
        "email": "bholu@example.com",
        "github": "https://github.com/yourusername"
    }
18. Expected Output
/
{
    "message": "Welcome to My Portfolio"
}
/profile
{
    "name": "Bholu Yadav",
    "role": "Software Developer",
    "skills": [
        "Python",
        "FastAPI",
        "Java",
        "React"
    ]
}
/contact
{
    "email": "bholu@example.com",
    "github": "https://github.com/yourusername"
}

## 📝 Practice Challenge

Built a simple **Portfolio API** with three endpoints.

- `/`
- `/profile`
- `/contact`

---

## 📸 Output

### Home

```json
{
    "message": "Welcome to My Portfolio"
}
```

### Profile

```json
{
    "name": "Bholu Yadav",
    "role": "Software Developer"
}
```

### Contact

```json
{
    "email": "your-email@example.com"
}
```

---

## 🎯 Learning Outcome

By completing Day 01, I can:

- Create a FastAPI application
- Run the application using Uvicorn
- Build simple REST APIs
- Return JSON responses
- Test APIs using Swagger UI
- Understand the basic FastAPI workflow

---

## 📅 Progress

- ✅ Day 01 Completed

---

## 🤝 Connect With Me

GitHub: https://github.com/O-Bholu

LinkedIn: https://linkedin.com/in/bholuyadav

---

⭐ If you found this project helpful, feel free to star the repository!
