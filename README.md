# Setup instructions

# 🏋️ Fitness Studio Booking API

A robust Backend API built with **FastAPI** to manage fitness class schedules and user bookings.

## 🚀 Features
- **JWT Authentication**: Secure signup and login system.
- **Class Management**: Create and view upcoming fitness sessions.
- **Smart Booking**: Prevents overbooking and automatically updates available slots.
- **Timezone Aware**: All timestamps are handled and stored in **IST (Asia/Kolkata)**.
- **Auto-Documentation**: Interactive Swagger UI at `/docs`.

## 🛠️ Tech Stack
- **Framework**: FastAPI
- **Database**: SQLite (SQLAlchemy ORM)
- **Security**: JWT (JSON Web Tokens) & Passlib (Bcrypt)

## 📦 Setup Instructions

1. **Clone the repo:**
   ```bash
   git clone <your-repo-link>
   cd fitness-booking-api