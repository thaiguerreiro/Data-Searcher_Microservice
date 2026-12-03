# Data-Searcher_Microservice

Needs flask installed

Call with:
```
Search exact
response = requests.post("http://localhost:5189/search/exact", json={
    "items": data,
    "trait": trait
    "search": searchTerm
    }
)

Search including
response = requests.post("http://localhost:5189/search/include", json={
    "items": data,
    "trait": trait
    "search": searchTerm
    }
)

```