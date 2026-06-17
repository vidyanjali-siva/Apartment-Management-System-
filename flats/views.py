import datetime
from django.shortcuts import render
from django.db.models import Sum
from .models import Payment, Expense, Flat, MonthlyReport

def home(request):
    # Get current month name 
    #current_month_number = datetime.date.today().month
    current_month_name = datetime.date.today().strftime("%B")
    #prev_month = (datetime.date.today().replace(day=1) - datetime.timedelta(days=1)).strftime("%B")

    # Payments and expenses for this month
    payments = Payment.objects.filter(month=current_month_name)
    expenses = Expense.objects.filter(month=current_month_name)


    # Totals for this month
    total_collected = payments.filter(status="Paid").aggregate(Sum('amount'))['amount__sum'] or 0
    total_expenses = expenses.aggregate(Sum('amount'))['amount__sum'] or 0

    # Last month balance (from MonthlyReport if available)
    # Get previous month name
    prev_month = (datetime.date.today().replace(day=1) - datetime.timedelta(days=1)).strftime("%B")
    try:
        last_month_balance = MonthlyReport.objects.get(month=prev_month).net_balance
    except MonthlyReport.DoesNotExist:
        last_month_balance = 0

        # Instead of fetching from MonthlyReport, calculate last month balance directly
    prev_payments = Payment.objects.filter(month=prev_month)
    prev_expenses = Expense.objects.filter(month=prev_month)


    prev_total_collected = prev_payments.filter(status="Paid").aggregate(Sum('amount'))['amount__sum'] or 0
    prev_total_expenses = prev_expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    #last_month_balance = prev_total_collected - prev_total_expenses
    #current_balance = last_month_balance + total_collected - total_expenses


    current_balance = prev_total_collected - prev_total_expenses + total_collected - total_expenses

     # Save/update MonthlyReport for current month
    report, created = MonthlyReport.objects.update_or_create(month=current_month_name,defaults={'net_balance': current_balance})
    flats = Flat.objects.all()



    return render(request, 'home.html', {
        'current_month_name': current_month_name,
        'prev_month': prev_month,
        'last_month_balance': last_month_balance,
        'total_collected': total_collected,
        'total_expenses': total_expenses,
        #'prev_payments': prev_payments,
       # 'prev_expenses': prev_expenses,
        'prev_total_collected': prev_total_collected,
        'prev_total_expenses': prev_total_expenses,
        'current_balance': current_balance,
        'flats': flats,
    })

def payments(request):
    payments = Payment.objects.all()
    return render(request, 'payments.html', {'payments': payments, })

def expenses(request):
    expenses = Expense.objects.all()
    return render(request, 'expenses.html', {'expenses': expenses, })

