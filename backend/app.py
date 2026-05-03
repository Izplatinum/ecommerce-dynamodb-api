from flask import Flask, jsonify
import boto3
from botocore.exceptions import ClientError

app = Flask(__name__)

dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
table = dynamodb.Table("Products")

@app.route("/")
def home():
    return jsonify({
        "message": "Scalable E-Commerce Backend API is running",
        "architecture": "Client -> Nginx -> Gunicorn -> Flask API -> DynamoDB"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/products")
def get_products():
    try:
        response = table.scan()
        return jsonify({
            "count": len(response.get("Items", [])),
            "products": response.get("Items", [])
        })
    except ClientError as e:
        return jsonify({
            "error": "Failed to fetch products",
            "details": str(e)
        }), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)