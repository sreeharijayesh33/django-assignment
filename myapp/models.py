from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
import time
import threading

# Question 1: Synchronous Test
class TestModel(models.Model):
    name = models.CharField(max_length=100)

@receiver(post_save, sender=TestModel)
def sync_handler(sender, instance, **kwargs):
    print("Signal started")
    time.sleep(2)  # 2 second delay
    print("Signal finished")

# Question 2: Thread Test
class ThreadModel(models.Model):
    name = models.CharField(max_length=100)

@receiver(post_save, sender=ThreadModel)
def thread_handler(sender, instance, **kwargs):
    print(f"Signal thread: {threading.get_ident()}")

# Question 3: Transaction Test
class TransactionModel(models.Model):
    name = models.CharField(max_length=100)

@receiver(post_save, sender=TransactionModel)
def transaction_handler(sender, instance, **kwargs):
    print(f"Signal: {instance.name} saved")
    # Uncomment next line to test rollback:
    # raise Exception("This will rollback everything!")
