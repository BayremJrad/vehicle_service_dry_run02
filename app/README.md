# Vehicle Service API (Python / Flask)

A simple Flask implementation of the **Vehicle Service API**, generated from the
Postman collection, OpenAPI spec, and SDK contract in this repo. It provides CRUD
operations over an in-memory list of vehicles.

## Endpoints

| Method   | Endpoint         | Description                | Success |
| -------- | ---------------- | -------------------------- | ------- |
| `POST`   | `/vehicles`      | Create a vehicle           | `201`   |
| `GET`    | `/vehicles`      | Get all vehicles           | `200`   |
| `GET`    | `/vehicles/<id>` | Retrieve a vehicle by ID   | `200`   |
| `PATCH`  | `/vehicles/<id>` | Update a vehicle by ID     | `200`   |
| `DELETE` | `/vehicles/<id>` | Delete a vehicle by ID     | `204`   |

## Authentication

All requests require an API key in the `X-API-Key` header (matches the collection auth).
The key defaults to `dev-secret-key` and can be overridden with the `API_KEY` env var.

## Setup & run

```bash
cd app
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

The server starts on `http://localhost:5000`. Point your Postman environment's
`baseUrl` variable at this URL to run the collection against it.

## Quick test

```bash
# Create a vehicle
curl -X POST http://localhost:5000/vehicles \
  -H "Content-Type: application/json" \
  -H "X-API-Key: dev-secret-key" \
  -d '{"nickName":"The Lisa Marie","vin":"4M2DV11W4RDJ53322","make":"Mercury","model":"Villager","year":"1994","miles":159864}'

# List all vehicles
curl http://localhost:5000/vehicles -H "X-API-Key: dev-secret-key"
```

## Notes

- Storage is in-memory, so data resets when the server restarts. Kept intentionally
  simple — swap in a database if you need persistence.
- Error responses follow the spec: `400` (missing `vin`), `404` (not found),
  `409` (duplicate VIN), and `500` (unexpected error).
