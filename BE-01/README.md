# BE-01: The Smallest Possible Python Backend

A bare-minimum, dependency-free Python backend server with two JSON endpoints.

## Endpoints

1. **Root (`GET /`)**
   - Returns a simple welcome message.
   - **Response:**
     ```json
     {
       "status": "success",
       "message": "Welcome to the smallest backend!"
     }
     ```

2. **Server Time (`GET /time`)**
   - Returns the current server time (epoch time and a human-readable representation).
   - **Response:**
     ```json
     {
       "epoch_time": 1783620576.9664538,
       "readable_time": "Fri Jul 10 02:09:36 2026"
     }
     ```

## How to Run

No external packages or dependencies are required. Just run:

```bash
python3 server.py
```

The server will start listening on port `8000`.

## How to Test

### Using `curl`

To test the root endpoint:
```bash
curl -i http://localhost:8000/
```

To test the server time endpoint:
```bash
curl -i http://localhost:8000/time
```

To test a non-existent route (returns a 404 response):
```bash
curl -i http://localhost:8000/invalid-route
```

### Using your Browser

Open your browser and navigate to:
- [http://localhost:8000/](http://localhost:8000/)
- [http://localhost:8000/time](http://localhost:8000/time)
