from flask import Flask, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from prometheus_client import make_wsgi_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware

app = Flask(__name__)

REQUEST_COUNT = Counter(
    "flask_http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "http_status"]
)

REQUEST_LATENCY = Histogram(
    "flask_http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["endpoint"]
)

@app.before_request
def start_timer():
    from time import time
    from flask import g
    g.start_time = time()

@app.after_request
def record_metrics(response):
    from flask import request, g
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.endpoint or "unknown",
        http_status=response.status_code
    ).inc()

    if hasattr(g, "start_time"):
        REQUEST_LATENCY.labels(
            endpoint=request.endpoint or "unknown"
        ).observe(__import__("time").time() - g.start_time)

    return response

@app.route("/")
def home():
    return "Hello, DevOps! Welcome to my AWS project."

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
