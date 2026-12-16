# The consoulhub app-server run (spokes-mcp T-0092): a tiny Python web app on port 8080.
FROM python:3.13-slim
WORKDIR /app
COPY web/server.py .
USER nobody
EXPOSE 8080
CMD ["python", "server.py"]
