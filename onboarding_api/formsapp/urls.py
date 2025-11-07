from django.urls import path
from . import views

urlpatterns = [
    # Loan
    path("loan/", views.LoanApplicationListCreateView.as_view(), name="loan-list-create"),
    path("loan/<int:pk>/", views.LoanApplicationDetailView.as_view(), name="loan-detail"),

    # Savings
    path("savings/", views.SavingsAccountListCreateView.as_view(), name="savings-list-create"),
    path("savings/<int:pk>/", views.SavingsAccountDetailView.as_view(), name="savings-detail"),

    # Business
    path("business/", views.BusinessRegistrationListCreateView.as_view(), name="business-list-create"),
    path("business/<int:pk>/", views.BusinessRegistrationDetailView.as_view(), name="business-detail"),

    # Document Upload
    path("upload/", views.DocumentUploadView.as_view(), name="document-upload"),
]
