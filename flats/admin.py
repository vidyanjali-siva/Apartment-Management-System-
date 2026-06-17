from django.contrib import admin
from .models import Expense, Payment, Flat, MonthlyReport # Add all your models here

# Register your models here.
admin.site.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('description', 'amount', 'date', 'bill_photo')

admin.site.register(Payment)
admin.site.register(Flat)
admin.site.register(MonthlyReport)