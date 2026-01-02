# 📝 Smart ToDo API

A robust, production-ready **Task Management Backend** built with **FastAPI**, **MongoDB Atlas**, and **JWT Authentication**.  
This API allows users to securely **register, login, and manage personal ToDo tasks** with full CRUD functionality.

---

## ✨ Features

- 🔐 **Secure Authentication**  
  User registration & login using `bcrypt` password hashing.

- 🪪 **JWT Authorization**  
  Protected routes using JSON Web Tokens (JWT).

- ☁️ **Cloud Database**  
  Integrated with **MongoDB Atlas** for persistent storage.

- 📋 **Smart Task Management**  
  Users can only **Create, View, Update, or Delete** their own tasks.

- 📚 **Auto Documentation**  
  Interactive API docs using **Swagger UI**.

---

## 🛠️ Tech Stack

- **Framework:** FastAPI (Python)
- **Database:** MongoDB (NoSQL)
- **Security:** JWT & Bcrypt
- **Server:** Uvicorn

---

## 📂 Project Structure

```text
Smart_ToDo_API/
├── app/
│   ├── main.py          # API Routes & Logic
│   ├── auth.py          # JWT & Security Functions
│   ├── database.py      # MongoDB Connection
│   ├── models.py        # Pydantic Schemas
│   └── __init__.py      # Package Marker
├── .env.example         # Environment Template
├── .gitignore           # Git ignore rules
├── requirements.txt     # Python Dependencies
├── Smart_ToDo_Collection.json  # Postman Collection
└── README.md            # Documentation
```

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/ankitkg5/Smart_ToDo_API
cd Smart_ToDo_API
```

### 2️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv
.\venv\Scripts\activate        # Windows
# source venv/bin/activate     # macOS/Linux
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Environment Configuration

Create a `.env` file in the root directory and add:

```env
MONGO_URL=your_mongodb_atlas_connection_string
SECRET_KEY=your_generated_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5️⃣ Run the API Server

```bash
python -m uvicorn app.main:app --reload
```

---

## 📖 Documentation & Testing

### 🔹 Swagger UI (Interactive API Docs)

After starting the server, open:

```
http://127.0.0.1:8000/docs
```

---

### 🔹 Postman Collection

- A pre-configured Postman collection is included:
  ```
  Smart_ToDo_Collection.json
  ```

#### Steps:
1. Import the collection into Postman.
2. Use **Register** and **Login** endpoints.
3. Copy the `access_token` from the login response.
4. Add it in **Authorization → Bearer Token**.
5. Access all **Task-related** endpoints securely.

---

## ✅ Status

✔ Production-ready  
✔ Secure  
✔ Scalable  
✔ Easy to Extend

---

