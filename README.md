# 💰 Expense Tracker CRUD REST API

A secure, multi-user **Expense Tracker REST API** built with **Python**, **Flask**, **SQLite**, and **JWT Authentication**. Every user can register, log in, and perform full CRUD (Create, Read, Update, Delete) operations on their own isolated expense records.

---

## 🚀 Features

- **User Authentication:** Secure user registration and login using hashed passwords (`Werkzeug`).
- **JWT Route Protection:** Stateless token-based access control using `Flask-JWT-Extended`.
- **Full CRUD Operations:** Add, view, edit, and delete personal expense entries.
- **User Data Isolation:** Relational database setup (`SQLAlchemy` + `SQLite`) ensuring users only access their own records.

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Database & ORM:** SQLite, Flask-SQLAlchemy
- **Security:** Flask-JWT-Extended, Werkzeug Security
- **API Testing:** Postman

---

## 📌 API Endpoints

### Authentication
| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :---: |
| `POST` | `/register` | Register a new user account | ❌ |
| `POST` | `/login` | Authenticate user & get JWT access token | ❌ |

### Expense Management (CRUD)
| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :---: |
| `POST` | `/expenses` | Add a new expense | ✅ |
| `GET` | `/expenses` | Get all expenses for logged-in user | ✅ |
| `PUT` | `/expenses/<id>` | Update an existing expense | ✅ |
| `DELETE` | `/expenses/<id>` | Delete an expense | ✅ |

---

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd expense-tracker-api
