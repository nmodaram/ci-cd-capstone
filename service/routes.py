"""
Counter service routes
"""
from flask import jsonify, url_for
from service import app
from service.common import status

# In-memory store of counters
COUNTERS = {}


@app.route("/")
def index():
    """Root URL response"""
    return jsonify(name="Counter REST API Service", version="1.0"), status.HTTP_200_OK


@app.route("/health")
def health():
    """Health check used by OpenShift probes"""
    return jsonify(status="OK"), status.HTTP_200_OK


@app.route("/counters", methods=["GET"])
def list_counters():
    """Lists all counters"""
    app.logger.info("Request to list all counters")
    return jsonify(COUNTERS), status.HTTP_200_OK


@app.route("/counters/<name>", methods=["POST"])
def create_counters(name):
    """Creates a counter"""
    app.logger.info("Request to create counter: %s", name)
    if name in COUNTERS:
        return jsonify(error=f"Counter {name} already exists"), status.HTTP_409_CONFLICT
    COUNTERS[name] = 0
    location_url = url_for("read_counters", name=name, _external=True)
    return (
        jsonify(name=name, counter=COUNTERS[name]),
        status.HTTP_201_CREATED,
        {"Location": location_url},
    )


@app.route("/counters/<name>", methods=["GET"])
def read_counters(name):
    """Reads a counter"""
    app.logger.info("Request to read counter: %s", name)
    if name not in COUNTERS:
        return jsonify(error=f"Counter {name} does not exist"), status.HTTP_404_NOT_FOUND
    return jsonify(name=name, counter=COUNTERS[name]), status.HTTP_200_OK


@app.route("/counters/<name>", methods=["PUT"])
def update_counters(name):
    """Increments a counter"""
    app.logger.info("Request to update counter: %s", name)
    if name not in COUNTERS:
        return jsonify(error=f"Counter {name} does not exist"), status.HTTP_404_NOT_FOUND
    COUNTERS[name] += 1
    return jsonify(name=name, counter=COUNTERS[name]), status.HTTP_200_OK


@app.route("/counters/<name>", methods=["DELETE"])
def delete_counters(name):
    """Deletes a counter"""
    app.logger.info("Request to delete counter: %s", name)
    COUNTERS.pop(name, None)
    return "", status.HTTP_204_NO_CONTENT
