# 99 Group Backend Technical Assignment

Backend technical assignment implementation using **Python**, **Tornado**, **SQLite**, and a simple **microservices architecture**.

---

## Overview

This project consists of 3 independent services:

1. Listing Service (provided by assignment)
2. User Service (implemented)
3. Public API Layer (implemented)

The Public API Layer communicates with internal services and exposes endpoints for external clients.

---

## Tech Stack

- Python 3
- Tornado
- SQLite
- Requests

---

## Project Structure

```bash
99-group-tech-assignment/
├── env/
├── listing_service.py
├── user_service.py
├── public_api.py
├── listings.db
├── users.db
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### 1. Create Virtual Environment

```bash
python3 -m venv env
```

### 2. Activate Environment

#### Mac / Linux

```bash
source env/bin/activate
```

#### Windows

```bash
env\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If requirements.txt is not available:

```bash
pip install tornado requests
```

---

## Run Services

Open **3 separate terminals**.

### Terminal 1 - Listing Service

```bash
python listing_service.py --port=6000 --debug=true
```

Runs on: `http://localhost:6000`

---

### Terminal 2 - User Service

```bash
python user_service.py
```

Runs on: `http://localhost:6001`

---

### Terminal 3 - Public API Layer

```bash
python public_api.py
```

Runs on: `http://localhost:7001`

> Note: Port 7001 is used during development because port 7000 was occupied locally.

---

## Public API Endpoints

### Create User

**Request**

```http
POST /public-api/users
Content-Type: application/json
```

**Body**

```json
{
  "name": "Aries"
}
```

**Example Curl**

```bash
curl -X POST http://localhost:7001/public-api/users \
-H "Content-Type: application/json" \
-d '{"name":"Aries"}'
```

---

### Create Listing

**Request**

```http
POST /public-api/listings
Content-Type: application/json
```

**Body**

```json
{
  "user_id": 1,
  "listing_type": "rent",
  "price": 5000
}
```

**Example Curl**

```bash
curl -X POST http://localhost:7001/public-api/listings \
-H "Content-Type: application/json" \
-d '{"user_id":1,"listing_type":"rent","price":5000}'
```

---

### Get Listings

**Request**

```http
GET /public-api/listings
```

**Example Curl**

```bash
curl http://localhost:7001/public-api/listings
```

**Sample Response**

```json
{
  "result": true,
  "listings": [
    {
      "id": 1,
      "user_id": 1,
      "listing_type": "rent",
      "price": 5000,
      "created_at": 1776542300435512,
      "updated_at": 1776542300435512,
      "user": {
        "id": 1,
        "name": "Aries",
        "created_at": 1776542294327834,
        "updated_at": 1776542294327834
      }
    }
  ]
}
```

---

## Architecture Flow

```text
Client
   ↓
Public API Layer (7001)
   ↓
 ┌───────────────┬───────────────┐
 ↓                               ↓
User Service (6001)      Listing Service (6000)
   ↓                               ↓
users.db                    listings.db
```

---

## Features Implemented

- Create user
- Get users
- Get user by ID
- Create listing
- Get listings
- Pagination support
- Merge listing + user data
- JSON API responses
- SQLite persistence

---

## Future Improvements

- Environment configuration (.env)
- Docker support
- Unit testing
- Better validation
- Async internal service calls
- Logging & monitoring
- Production deployment config

---

## Author

Aries Pujie Prasetio
