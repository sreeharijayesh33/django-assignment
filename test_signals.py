import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from myapp.models import TestModel, ThreadModel, TransactionModel
import threading
import datetime
from django.db import transaction

# Test 1: Synchronous
def test_sync():
    print("=== Test 1: Synchronous ===")
    print(f"Before: {datetime.datetime.now().strftime('%H:%M:%S')}")
    TestModel.objects.create(name="test")
    print(f"After: {datetime.datetime.now().strftime('%H:%M:%S')}")

# Test 2: Same Thread
def test_thread():
    print("\n=== Test 2: Same Thread ===")
    print(f"Main thread: {threading.get_ident()}")
    ThreadModel.objects.create(name="test")

# Test 3: Same Transaction
def test_transaction():
    print("\n=== Test 3: Same Transaction ===")
    print(f"Before: {TransactionModel.objects.count()} objects")
    try:
        with transaction.atomic():
            TransactionModel.objects.create(name="test")
    except Exception as e:
        print(f"Error: {e}")
    print(f"After: {TransactionModel.objects.count()} objects")

if __name__ == "__main__":
    test_sync()
    test_thread()
    test_transaction()