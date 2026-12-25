import logging

from flask import Flask


app = Flask(__name__)


@app.get("/")
def index():
    return {"message": "SERVICERUNNING"}


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    logging.info("SERVICERUNNING")
    logging.info("Listening on port 8000")
    app.run(host="0.0.0.0", port=8000)
