# Jahnon On Wheels - Backend API ⚙️

This repository contains the **Backend API Source Code** for **Jahnon On Wheels**, a catering and logistics platform designed to manage high-throughput operations during focused weekend shifts.

> ⚠️ **Note:** This is a sanitized "Mirror" repository. Sensitive information such as actual Database URLs, Django Secret Keys, and WhatsApp API Credentials have been replaced with placeholders. The models, logic, and API structure remain exactly as used in production.

## 🔗 Live Application
- **Frontend App:** [jahnononweels.netlify.app](https://jahnononweels.netlify.app)
- *(Backend is hosted on Render and serves as a headless API)*

## 🛠 Tech Stack
- **Python 3.x**
- **Django & Django REST Framework (DRF)** 
- **PostgreSQL** (Production) / **SQLite** (Local Dev)
- **Waitress** for synchronous production serving.
- **Server-Sent Events (SSE)** for real-time live updates.

---

## 🏗 System Architecture & Key Modules

### 1. Robust Order Processing Engine
The core purpose of this backend is to process and manage a massive influx of orders occurring simultaneously during Saturday mornings.
- Validates real-time inventory levels to prevent double-booking of limited items (e.g., specific pastry types).
- Calculates complex dynamic totals depending on delivery surcharges versus local pickup rules.

### 2. Multi-Location Inventory Sync (SSE)
Since orders are fulfilled from multiple Point of Sale locations (Yavne and Ayyanot), inventory must remain perfectly synchronized.
- Implements a lightweight **Server-Sent Events (SSE)** channel endpoint allowing connected React clients (Manager Dashboards) to receive instant updates the moment any inventory counts change, without resorting to heavy WebSockets.

### 3. Automated WhatsApp Notifications (GreenAPI)
Integrated directly via HTTP to GreenAPI to handle customer communications autonomously.
- Sends OTP (One Time Password) codes for secure, password-less customer logins.
- Dispatches formatted Order Confirmations outlining pickup locations, order summaries, and total amounts strictly formatted for Israeli local numbers (`+972...`).

### 4. Custom JWT Authentication
- Utilizes custom JWT token generation and validation for customers (`api/auth_views.py`), securely handling long-lived login sessions decoupled from Django's built-in Admin session logic.
- Differentiates strictly between `Customer` objects and administrative Staff/Managers.

---

## ⚙️ Running Locally
To run this project locally:

1. Clone the repository and navigate into it.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run migrations:
   ```bash
   python manage.py migrate
   ```
5. Start the development server:
   ```bash
   python manage.py runserver
   ```

*Designed and Developed by [Shaked Goren](https://github.com/shakedgoren)*
