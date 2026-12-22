.PHONY: install run test clean docker-build docker-run

install:
    pip install -r requirements.txt

run:
    uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
    pytest -v

clean:
    rm -rf data/app.db .pytest_cache __pycache__

docker-build:
    docker build -t api-service-template .

docker-run:
    docker run -p 8000:8000 --env-file .env api-service-template
