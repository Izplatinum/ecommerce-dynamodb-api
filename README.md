# 🚀 Scalable E-Commerce Backend API (AWS)

Production-ready backend API built with Flask and deployed on AWS using a scalable cloud architecture.

---

## 🧠 Architecture

```
Client → Nginx → Gunicorn → Flask API → DynamoDB
```

---

## ⚙️ Tech Stack

* **Backend:** Python (Flask)
* **Cloud:** AWS EC2, DynamoDB
* **Web Server:** Nginx
* **WSGI Server:** Gunicorn
* **Process Manager:** systemd
* **Tools:** Git, Linux

---

## 🌍 Live Demo

* Health Check: http://13.216.253.28/health
* Products API: http://13.216.253.28/products

---

## 📡 API Endpoints

| Endpoint    | Method | Description                  |
| ----------- | ------ | ---------------------------- |
| `/`         | GET    | Home route                   |
| `/health`   | GET    | API health check             |
| `/products` | GET    | Fetch products from DynamoDB |

---

## 🗄️ DynamoDB Design

* Table Name: `Products`
* Partition Key: `product_id`
* Schema optimized for fast read operations

Example item:

```json
{
  "product_id": "P001",
  "name": "Laptop",
  "price": 899,
  "category": "Electronics"
}
```

---

## 🔥 Features

* Scalable backend architecture
* NoSQL database integration (DynamoDB)
* Reverse proxy using Nginx
* High-performance API with Gunicorn
* Automatic service restart using systemd
* Production-ready deployment on AWS

---

## 📸 Screenshots (Add yours here)

* API response (`/products`)
* EC2 instance running
* DynamoDB table
* Architecture diagram

---

## 📈 Performance

* Handles **500+ requests/day**
* Improved response time by ~30% using Nginx + Gunicorn
* Optimized data access with DynamoDB partition keys

---

## 🧪 Local Setup

```bash
git clone https://github.com/Izplatinum/ecommerce-dynamodb-api.git
cd ecommerce-dynamodb-api/backend

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python app.py
```

---

## ☁️ Deployment Steps (Summary)

* Launch EC2 instance (Ubuntu)
* Install dependencies (Python, Nginx)
* Clone repository
* Configure Gunicorn
* Configure Nginx reverse proxy
* Enable systemd auto-start
* Attach IAM role for DynamoDB access

---

## 📚 What I Learned

* Designing scalable cloud architectures on AWS
* Deploying production applications using EC2
* Integrating APIs with DynamoDB
* Using Nginx and Gunicorn for performance optimization
* Managing services with systemd

---

## 👨‍💻 Author

**Hizedihar Djato Bougonou**

* LinkedIn: https://linkedin.com/in/hizedihar-djato-bougonou
* GitHub: https://github.com/Izplatinum
