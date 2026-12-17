from pathlib import Path
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.views import LoginView
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, render, redirect
from .forms import RegisterForm, UploadForm
from .models import UploadedFile
from django.contrib.auth.models import User

def home(request):
    return render(request, "accounts/home.html")

def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created. Welcome!")
            return redirect("dashboard")
        messages.error(request, "Please review the fields below.")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})

class SiteLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True

@login_required
def dashboard(request):
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.owner = request.user
            item.original_name = Path(item.file.name).name[:255]
            item.size = item.file.size
            item.save()
            messages.success(request, "File uploaded successfully.")
            return redirect("dashboard")
        messages.error(request, "Please check the file and try again.")
    else:
        form = UploadForm()
    uploads = UploadedFile.objects.filter(owner=request.user)
    return render(request, "accounts/dashboard.html", {"upload_form": form, "uploads": uploads})

def staff_check(user):
    return user.is_authenticated and user.is_staff

@user_passes_test(staff_check, login_url="login")
def admin_panel(request):
    users = User.objects.order_by("-date_joined")
    uploads = UploadedFile.objects.select_related("owner").order_by("-uploaded_at")
    return render(request, "accounts/admin_panel.html", {"users": users, "uploads": uploads, "user_count": users.count(), "upload_count": uploads.count()})

@login_required
def download_file(request, pk):
    item = get_object_or_404(UploadedFile, pk=pk)
    if item.owner_id != request.user.id and not request.user.is_staff:
        raise Http404
    response = FileResponse(item.file.open("rb"), as_attachment=True, filename=item.original_name)
    return response

@login_required
def delete_file(request, pk):
    if request.method != "POST":
        raise Http404
    item = get_object_or_404(UploadedFile, pk=pk)
    if item.owner_id != request.user.id and not request.user.is_staff:
        raise Http404
    item.file.delete(save=False)
    item.delete()
    messages.success(request, "File deleted.")
    return redirect("admin_panel" if request.user.is_staff else "dashboard")

@login_required
@user_passes_test(staff_check, login_url="login")
def delete_user(request, pk):
    if request.method != "POST":
        raise Http404
    target = get_object_or_404(User, pk=pk)
    if target.is_superuser:
        messages.error(request, "Superuser accounts cannot be deleted from this panel.")
    else:
        target.delete()
        messages.success(request, "User deleted.")
    return redirect("admin_panel")
