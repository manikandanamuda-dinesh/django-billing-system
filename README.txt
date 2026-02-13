# Billing System Project

### Setup Instructions
1. **Install Dependencies:** `pip install -r requirements.txt`
2. **Database Setup:** `python manage.py migrate`
3. **Start Redis:** Ensure Redis server is running on port 6379.

### Execution Steps
1. **Run Web Server:** `python manage.py runserver`
2. **Run Celery Worker:** `celery -A billing_system worker --loglevel=info -P solo`

### Key Features
- Dynamic invoice generation with tax calculations.
- Net price rounding using `math.floor`.
- Currency denomination breakdown for balance.
- Background email processing using Celery and Redis.
