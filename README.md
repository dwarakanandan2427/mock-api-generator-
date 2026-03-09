# GenAI Mock API Generator

This is a  project that explores the idea of **generating mock APIs from a simple text prompt**.

Instead of manually creating test APIs for development, the system takes a prompt like *“create API for users”* and automatically generates a mock endpoint with fake data. This can help developers quickly simulate backend services while building or testing applications.

The project is inspired by the concept of **Generative AI for developer tools**, where systems can interpret user intent and generate useful infrastructure automatically.

---

## What the project does

* Accepts a simple prompt describing the API you want
* Detects the entity mentioned in the prompt (users, products, orders, etc.)
* Dynamically creates a mock API endpoint
* Returns fake data for that endpoint

This allows quick testing without building a full backend.

Example prompt:

```
create api for users
```

Generated endpoint:

```
/mock/users
```

Example response:

```json
{
  "entity": "users",
  "mock_data": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com"
    }
  ]
}
```

---

## Project structure

```
genai-mock-api
│
├── main.py             # FastAPI server and dynamic endpoint generation
├── prompt_parser.py    # Extracts entity names from prompts
├── api_generator.py    # Generates fake data for mock APIs
├── requirements.txt    # Project dependencies
└── README.md
```

---

## How to run the project

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/genai-mock-api.git
cd genai-mock-api
```

Install dependencies:

```
pip install -r requirements.txt
```

Start the server:

```
uvicorn main:app --reload
```

Open the browser and go to:

```
http://127.0.0.1:8000/docs
```

FastAPI automatically provides an interactive API interface where you can test the endpoints.

---

## Example usage

Generate a new API using a prompt:

```
GET /generate?prompt=create api for users
```

The system will respond with the endpoint that was created.

Then call the endpoint:

```
GET /mock/users
```

You will receive fake data generated using the Faker library.

---

## Technologies used

* Python
* FastAPI
* Uvicorn
* Faker

---

## Why I built this

While learning about APIs and mock servers, I wanted to experiment with the idea of **automatically generating APIs based on user intent**.

This project is a simple prototype showing how that could work. In the future, this concept could be expanded with real AI models to generate more complex APIs.

---

## Possible improvements

Some ideas for improving the project:

* Use an LLM to understand prompts more accurately
* Support generating multiple endpoints from one prompt
* Automatically generate OpenAPI schemas
* Add error simulation (400, 404, 500 responses)
* Create a UI for generating APIs visually

---

## Note

This project is mainly for learning and experimentation with APIs and Generative AI ideas.
