from django.urls import path
from django.shortcuts import redirect
from . import views

urlpatterns = [
    path("", lambda request: redirect("login"), name="home"),

    path("login/", views.login_view, name="login"),
    path("logout/", views.user_logout, name="logout"),

    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("staff-dashboard/", views.staff_dashboard, name="staff_dashboard"),
    path("student-dashboard/", views.student_dashboard, name="student_dashboard"),

    # Add/Delete users
    path("add-user/<str:role>/", views.add_user, name="add_user"),
    path("delete-staff/<int:user_id>/", views.delete_staff, name="delete_staff"),
    path("delete-student/<int:user_id>/", views.delete_student, name="delete_student"),
]
