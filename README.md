# FastAPI Discriminated Union Query Params Demo

This project demonstrates how to use discriminated unions with query parameters in FastAPI using Pydantic models.

## Features

- FastAPI GET endpoint that accepts different model types based on a discriminator field
- Uses Pydantic's discriminated unions with `Annotated` and `Field(discriminator="type")`
- Two model types: `ModelA` and `ModelB`
- Comprehensive test suite

## Project Structure

```
bug_query_params/
├── pyproject.toml      # Poetry dependencies
├── main.py            # FastAPI application
├── models.py          # Pydantic models with discriminated union
├── test_main.py       # Test suite
└── README.md          # This file
```

## Installation

This project uses Poetry for dependency management. Make sure you have Poetry installed, then run:

```bash
poetry install
```

## Running the Application

Start the FastAPI server:

```bash
poetry run uvicorn main:app --reload
```

The server will start at `http://localhost:8000`.

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Usage Examples

### ModelA (type="a")

```bash
curl "http://localhost:8000/query?type=a&value_a=hello&count=5"
```

Response:
```json
{
  "received_model": {
    "type": "a",
    "value_a": "hello",
    "count": 5
  },
  "model_type": "ModelA"
}
```

### ModelB (type="b")

```bash
curl "http://localhost:8000/query?type=b&value_b=world&score=3.14"
```

Response:
```json
{
  "received_model": {
    "type": "b",
    "value_b": "world",
    "score": 3.14
  },
  "model_type": "ModelB"
}
```

## Running Tests

Run the test suite with pytest:

```bash
poetry run pytest
```

For verbose output:

```bash
poetry run pytest -v
```

For coverage report:

```bash
poetry run pytest --cov=. --cov-report=html
```

## Models

### ModelA
- `type`: Must be "a" (discriminator field)
- `value_a`: String value (required)
- `count`: Integer count (default: 0)

### ModelB
- `type`: Must be "b" (discriminator field)
- `value_b`: String value (required)
- `score`: Float score (default: 0.0)

## How It Works

The project uses a dependency function (`parse_query_model`) to parse query parameters and construct the appropriate model based on the `type` discriminator. FastAPI's dependency injection system provides this parsed model to the endpoint handler.

The discriminated union is defined using Pydantic's `Annotated` and `Field(discriminator="type")`, which ensures type safety and proper validation.

## License

MIT

