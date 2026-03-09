from fastapi import FastAPI
from prompt_parser import parse_prompt
from api_generator import generate_mock

app = FastAPI(title="GenAI Mock API Generator")


@app.get("/")
def home():
    return {"message": "GenAI Mock API Generator Running"}


# Prompt → API generation
@app.get("/generate")
def generate_api(prompt: str):

    entity = parse_prompt(prompt)
    data = generate_mock(entity)

    return {
        "prompt": prompt,
        "generated_endpoint": f"/mock/{entity}",
        "sample_response": data
    }


# Dynamic endpoint
@app.get("/mock/{entity}")
def mock_api(entity: str):

    data = generate_mock(entity)

    return {
        "entity": entity,
        "mock_data": data
    }