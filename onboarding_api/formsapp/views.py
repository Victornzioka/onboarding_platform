from rest_framework import generics, permissions
from .models import LoanApplication, SavingsAccount, BusinessRegistration, Document
from .serializers import (
    LoanApplicationSerializer,
    SavingsAccountSerializer,
    BusinessRegistrationSerializer,
    DocumentSerializer,
)

# --- Loan Views ---
class LoanApplicationListCreateView(generics.ListCreateAPIView):
    serializer_class = LoanApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return LoanApplication.objects.filter(user=self.request.user)


class LoanApplicationDetailView(generics.RetrieveAPIView):
    serializer_class = LoanApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return LoanApplication.objects.filter(user=self.request.user)


# --- Savings Views ---
class SavingsAccountListCreateView(generics.ListCreateAPIView):
    serializer_class = SavingsAccountSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SavingsAccount.objects.filter(user=self.request.user)


class SavingsAccountDetailView(generics.RetrieveAPIView):
    serializer_class = SavingsAccountSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SavingsAccount.objects.filter(user=self.request.user)


# --- Business Views ---
class BusinessRegistrationListCreateView(generics.ListCreateAPIView):
    serializer_class = BusinessRegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return BusinessRegistration.objects.filter(user=self.request.user)


class BusinessRegistrationDetailView(generics.RetrieveAPIView):
    serializer_class = BusinessRegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return BusinessRegistration.objects.filter(user=self.request.user)


# --- Document Upload View ---
class DocumentUploadView(generics.ListCreateAPIView):
    serializer_class = DocumentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Document.objects.filter(user=self.request.user)
