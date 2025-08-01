# Train API Project

This is a RESTful API built with FastAPI, designed to manage train information. 


# Key Features

- Create, list, update, and delete trains.
- Filter trains by destination or departure time.
- In-memory data storage using a simple list (`trains_db`).
- Request/response validation with Pydantic v2.
- Custom error handling for missing or invalid data.
- Automated testing with Pytest.
- Fully containerized using Docker.


# Instructions

Build the app:

- docker-compose up --build -d

Run the tests:

- docker-compose run --rm test