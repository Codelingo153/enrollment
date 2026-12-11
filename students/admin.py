from django.contrib import admin

from .models import Student


class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_number', 'last_name', 'first_name', 'course', 'year_level', 'section', 'status')
    list_filter = ('status', 'year_level', 'section')
    search_fields = ('student_number', 'first_name', 'last_name')

    fieldsets = (
        ('Personal Info', {
            'fields': ('student_number', 'first_name', 'middle_name', 'last_name', 'birthdate', 'sex', 'photo'),
        }),
        ('Contact Info', {
            'fields': ('email', 'phone', 'address'),
        }),
        ('Background Info', {
            'fields': ('place_of_birth', 'guardian_name', 'guardian_phone', 'previous_school'),
        }),
        ('Academic Info', {
            'fields': ('course', 'year_level', 'section', 'status'),
        }),
    )


admin.site.register(Student, StudentAdmin)