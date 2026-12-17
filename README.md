# Nova Interactive Django Portal — extended version

Includes Django registration/login/logout, protected dashboard, staff-only admin panel, file uploads, ownership checks, CSRF-protected delete actions, and Django's built-in admin.

## Run on Windows PowerShell
```powershell
py -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations accounts
python manage.py migrate
python manage.py create_demo_admin
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Demo administrator (local practice only)
Username: `admin`
Password: `Admin@12345`
Admin panel: http://127.0.0.1:8000/admin-panel/
Django built-in admin: http://127.0.0.1:8000/admin/

The demo command sets this local password each time it is run. Change it before deployment. Do not expose this development app publicly with DEBUG enabled or the demo credentials.

## File uploads
Authenticated users can upload PDF, DOCX, TXT, PNG, JPG, and JPEG files up to 5 MB. Users can download/delete their own files. Staff can view/download/delete all uploads from the admin panel. Files are served through authenticated views rather than public media URLs.

## Security notes
CSRF middleware remains enabled. Upload validation checks filename extension and size; this is a learning project, not a malware scanner. Do not upload untrusted files to a production server without content inspection, safe storage, and malware scanning. Configure HTTPS, secure cookies, environment-based SECRET_KEY, DEBUG=False, and ALLOWED_HOSTS before deployment.
