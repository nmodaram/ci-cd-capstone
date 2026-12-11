FROM python:3.9-slim

# Create working folder and install dependencies
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the application contents
COPY service/ ./service/

# Run as a non-root user (OpenShift assigns an arbitrary UID in group 0)
RUN useradd --uid 1001 --create-home --gid 0 theia && \
    chown -R 1001:0 /app && chmod -R g=u /app
USER 1001

# Expose the port and start the service
EXPOSE 8000
CMD ["gunicorn", "--bind=0.0.0.0:8000", "--log-level=info", "service:app"]
