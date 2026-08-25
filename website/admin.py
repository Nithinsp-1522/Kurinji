from django.contrib import admin

from django.contrib import admin

from .models import (
    TeamMember,
    Program,
    Payment,
    Salary,
    Expense,
    Song,
    GalleryItem,
)


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "role",
        "phone",
        "email",
        "is_active",
    )
    list_filter = ("role", "is_active")
    search_fields = ("name", "phone", "email")


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "event_date",
        "venue",
        "status",
        "agreed_amount",
    )
    list_filter = ("status", "event_date")
    search_fields = ("title", "venue")
    date_hierarchy = "event_date"


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        "payer",
        "program",
        "amount",
        "payment_date",
        "payment_method",
    )
    list_filter = ("payment_method", "payment_date")
    search_fields = ("payer", "reference")
    date_hierarchy = "payment_date"


@admin.register(Salary)
class SalaryAdmin(admin.ModelAdmin):
    list_display = (
        "member",
        "amount",
        "payment_month",
        "payment_date",
        "status",
    )
    list_filter = ("status", "payment_month")
    search_fields = ("member__name",)
    date_hierarchy = "payment_month"


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = (
        "description",
        "category",
        "amount",
        "expense_date",
        "paid_by",
    )
    list_filter = ("category", "expense_date")
    search_fields = ("description", "notes")
    date_hierarchy = "expense_date"


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "artist",
        "language",
        "is_active",
    )
    list_filter = ("language", "is_active")
    search_fields = ("title", "artist")


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "media_type",
        "event_date",
        "is_featured",
        "is_active",
    )
    list_filter = (
        "media_type",
        "is_featured",
        "is_active",
    )
    search_fields = ("title", "description")
    date_hierarchy = "event_date"
