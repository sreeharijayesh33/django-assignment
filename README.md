# Answers
Question 1: Are Django signals executed synchronously or asynchronously?
Answer: Django signals are executed synchronously by default. This means that when a signal is sent, the execution of the sender pauses and waits for all the signal receivers to complete before continuing.

Question 2: Do Django signals run in the same thread as the caller?
Answer: Yes, Django signals run in the SAME THREAD as the caller by default.

Question 3: Do Django signals run in the same database transaction as the caller?
Answer: Yes, Django signals run in the SAME DATABASE TRANSACTION as the caller by default. This means if the signal handler raises an exception, it will rollback the entire transaction including the original operation that triggered the signal.


# Django Trainee Assignment

Simple demonstration of Django signals and custom Python class.

## Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate

