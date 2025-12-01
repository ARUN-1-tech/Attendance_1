from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser

# ---------------- Helper ----------------
def _redirect_by_role(user):
    if user.is_superuser or user.role == "admin":
        return redirect("admin_dashboard")
    elif user.role == "staff":
        return redirect("staff_dashboard")
    else:
        return redirect("student_dashboard")

# ---------------- Login ----------------
def login_view(request):
    if request.user.is_authenticated:
        return _redirect_by_role(request.user)

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(request, username=username, password=password)
        if user and user.is_active:
            login(request, user)
            return _redirect_by_role(user)
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "login.html")

# ---------------- Dashboards ----------------
@login_required
def admin_dashboard(request):
    if not request.user.is_superuser and request.user.role != "admin":
        return _redirect_by_role(request.user)
    staff_list = CustomUser.objects.filter(role="staff", is_superuser=False)
    student_list = CustomUser.objects.filter(role="student", is_superuser=False)
    return render(request, "admin_dashboard.html", {
        "staff_list": staff_list,
        "student_list": student_list
    })

@login_required
def staff_dashboard(request):
    if request.user.is_superuser or request.user.role == "admin":
        return redirect("admin_dashboard")
    if request.user.role != "staff":
        return _redirect_by_role(request.user)
    return render(request, "staff_dashboard.html")

@login_required
def student_dashboard(request):
    if request.user.is_superuser or request.user.role == "admin":
        return redirect("admin_dashboard")
    if request.user.role == "staff":
        return redirect("staff_dashboard")
    return render(request, "student_dashboard.html")

# ---------------- Add/Delete Users (Admin only) ----------------
@login_required
def add_user(request, role):
    if not request.user.is_superuser and request.user.role != "admin":
        return redirect("login")

    role = role.lower()
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, f"Username '{username}' already exists!")
            return redirect("add_user", role=role)

        if role == "staff":
            CustomUser.objects.create_user(username=username, password=password, role="staff")
        elif role == "student":
            CustomUser.objects.create_user(username=username, password=password, role="student")
        messages.success(request, f"{role.capitalize()} '{username}' added successfully.")
        return redirect("admin_dashboard")

    return render(request, "add_user_form.html", {"role": role.capitalize()})

@login_required
def delete_staff(request, user_id):
    if not request.user.is_superuser and request.user.role != "admin":
        return redirect("login")
    user = get_object_or_404(CustomUser, id=user_id, role="staff", is_superuser=False)
    user.delete()
    messages.success(request, "Staff deleted successfully.")
    return redirect("admin_dashboard")

@login_required
def delete_student(request, user_id):
    if not request.user.is_superuser and request.user.role != "admin":
        return redirect("login")
    user = get_object_or_404(CustomUser, id=user_id, role="student", is_superuser=False)
    user.delete()
    messages.success(request, "Student deleted successfully.")
    return redirect("admin_dashboard")

# ---------------- Logout ----------------
def user_logout(request):
    logout(request)
    return redirect("login")
