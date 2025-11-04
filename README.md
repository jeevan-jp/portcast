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


# Docker commands:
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
