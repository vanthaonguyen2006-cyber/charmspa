# Import công cụ quản trị của Django
from django.contrib import admin

# Import model Tài khoản và hàm kiểm tra quyền
from .models import LichSuTaiKhoan, NhanVien, TaiKhoan
<<<<<<< Updated upstream

=======
>>>>>>> Stashed changes

# Đăng ký model Tài khoản trên trang Admin
admin.site.register(TaiKhoan)
admin.site.register(LichSuTaiKhoan)
admin.site.register(NhanVien)
