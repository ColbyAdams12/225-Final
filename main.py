from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>DevOps Final Project</h1>
    <h2>CI/CD Pipeline Demonstration</h2>
    <p>Created by Colby Adams</p>
    <p>Successfully deployed using Jenkins, Docker, and Kubernetes.</p>
    """


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)  # nosec B104
