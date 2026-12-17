from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import home, register_view, dashboard, SiteLoginView, admin_panel, download_file, delete_file, delete_user

urlpatterns = [
    path("", home, name="home"),
    path("register/", register_view, name="register"),
    path("login/", SiteLoginView.as_view(), name="login"),
    path("dashboard/", dashboard, name="dashboard"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("admin-panel/", admin_panel, name="admin_panel"),
    path("files/<int:pk>/download/", download_file, name="download_file"),
    path("files/<int:pk>/delete/", delete_file, name="delete_file"),
    path("admin-panel/users/<int:pk>/delete/", delete_user, name="delete_user"),
]
