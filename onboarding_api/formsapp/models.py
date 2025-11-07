from django.db import models
from django.contrib.auth import get_user_model
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

User = get_user_model()

# --- Loan Application ---
class LoanApplication(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="loan_applications")
    full_name = models.CharField(max_length=100)
    national_id = models.CharField(max_length=20)
    loan_amount = models.DecimalField(max_digits=10, decimal_places=2)
    purpose = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"LoanApplication({self.full_name}, {self.loan_amount})"


# --- Savings Account ---
class SavingsAccount(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="savings_accounts")
    full_name = models.CharField(max_length=100)
    national_id = models.CharField(max_length=20)
    initial_deposit = models.DecimalField(max_digits=10, decimal_places=2)
    account_type = models.CharField(max_length=50, choices=[
        ("regular", "Regular Savings"),
        ("fixed", "Fixed Deposit"),
    ])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SavingsAccount({self.full_name}, {self.account_type})"


# --- Business Registration ---
class BusinessRegistration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="business_registrations")
    business_name = models.CharField(max_length=100)
    registration_number = models.CharField(max_length=50)
    owner_name = models.CharField(max_length=100)
    business_type = models.CharField(max_length=50)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"BusinessRegistration({self.business_name})"


# --- Document Upload Model ---
class Document(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="documents")

    # Link document to any form record
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey("content_type", "object_id")

    file = models.FileField(upload_to="uploads/documents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.file.name}"