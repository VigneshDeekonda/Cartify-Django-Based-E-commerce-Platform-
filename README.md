#  Cartify

A full-stack e-commerce platform built with Django, with user accounts, a shopping cart, order placement, payments and email verification.

## Features

- Custom user model with registration, login and email verification
- Cart for both logged-in and guest (session) users
- Product browsing and order placement
- Payment integration ([add gateway, e.g. Razorpay])
- Responsive UI with Bootstrap

## Tech Stack

Python, Django, HTML, CSS, Bootstrap, SQLite, Git

## Run Locally

```bash
git clone https://github.com/VigneshDeekonda/Cartify-Django-Based-E-commerce-Platform-.git
cd Cartify-Django-Based-E-commerce-Platform-
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Create a `.env` file with your secret key, email credentials and payment keys:

```
SECRET_KEY=your-secret-key
EMAIL_HOST_USER=your-email
EMAIL_HOST_PASSWORD=your-app-password
PAYMENT_KEY=your-key
```

## Author

**Vignesh Deekonda** · [GitHub](https://github.com/VigneshDeekonda)
