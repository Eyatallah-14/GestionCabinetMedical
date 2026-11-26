
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Doctor, Patient, Specialty


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    pass


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations médecin", {
            "fields": ("license_number", "phone", "specialties")
        }),
    )

    fieldsets = UserAdmin.fieldsets + (
        ("Informations médecin", {
            "fields": ("license_number", "phone", "specialties")
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ("license_number",)
        return ()


@admin.register(Patient)
class PatientAdmin(UserAdmin):

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations patient", {
            "fields": ("national_id", "phone", "birth_date")
        }),
    )

    fieldsets = UserAdmin.fieldsets + (
        ("Informations patient", {
            "fields": ("national_id", "phone", "birth_date")
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ("national_id",)
        return ()


admin.site.register(Specialty)
