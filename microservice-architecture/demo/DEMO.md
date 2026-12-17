# MICROSERVICE ARCHITECTURE METHOD

Goal: To create an independently running process (in contrast to modular programming).

Implementation Method:
Instead of importing `hello()` directly as a Python module inside the same program (`from hello_service import hello`), the application is split into two separate processes that communicate over HTTP:

1. **Service Process (`hello_service.py`):** Uses `Flask` to start a standalone HTTP server listening on port `5001` and exposes a `GET /hello` route that returns `"Hello World"`.
2. **Client Process (`main.py`):** Uses `requests` to send an HTTP `GET` request to `http://localhost:5001/hello` and prints the response text without importing any code from `hello_service.py`.

Execution (using two separate terminals from the repository root):

```zsh
# Terminal 1 — Start the microservice
source .venv/bin/activate
python microservice-architecture/demo/hello_service.py
```

```zsh
# Terminal 2 — Call the microservice from the client
source .venv/bin/activate
python microservice-architecture/demo/main.py
```

Achievement:
Decoupled execution across independent OS processes with separate memory spaces, communicating strictly through a network API (`GET http://localhost:5001/hello`). Unlike modular programming—where caller and callee share a single runtime—the service can be started, restarted, scaled, or even rewritten in a different language without modifying `main.py`.
