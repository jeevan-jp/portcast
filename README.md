# Folder Structure
├── .
│   ├── app
│   │   ├── models
│   │   │   ├── mixins.py - mixins to auto populate essential columns in sql tables
│   │   │   ├── models.py - sql model
│   │   │   └── schemas.py - api schema etc
│   │   ├── repositories
│   │   │   ├── dictionary_repo.py
│   │   │   └── para_repo.py
│   │   ├── services
│   │   │   └── paragraph_service.py
│   │   ├── utils
│   │   │   └── datetime.py
│   │   ├── clients.py
│   │   ├── db.py - database configuration
│   │   └── main.py
│   ├── tests
│   │   ├── conftest.py
│   │   └── test_fetch.py
│   ├── .env
│   ├── Dockerfile
│   ├── README.md
│   ├── docker-compose.yml
│   └── requirements.txt

# Run Locally
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

# Run Tests from root directory
PYTHONPATH=$(pwd) pytest tests

# Run Docker Commands:
#### build image
```
docker compose build api
```

#### Start the container
```
docker compose up -d api
```

#### Check logs
```
docker compose logs -f api
```
