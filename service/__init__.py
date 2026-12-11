"""
Package: service
Creates the Flask app and logs a startup banner
"""
import logging
from flask import Flask

app = Flask(__name__)

# Import routes after the app is created to avoid circular imports
from service import routes  # noqa: E402,F401  pylint: disable=wrong-import-position,cyclic-import

# Send application logs through gunicorn's handlers when running under gunicorn
gunicorn_logger = logging.getLogger("gunicorn.error")
if gunicorn_logger.handlers:
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)
else:
    app.logger.setLevel(logging.INFO)

app.logger.info(70 * "*")
app.logger.info("  S E R V I C E   R U N N I N G  ".center(70, "*"))
app.logger.info(70 * "*")
