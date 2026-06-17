from django.db import models
from django.utils import timezone



class Flat(models.Model):
    flat_no = models.CharField(max_length=10)
    owner_name = models.CharField(max_length=100)


    def __str__(self):
        return f"{self.flat_no} - {self.owner_name}"

class Payment(models.Model):
    MONTH_CHOICES = [
        ('January', 'January'),
        ('February', 'February'),
        ('March', 'March'),
        ('April', 'April'),
        ('May', 'May'),
        ('June', 'June'),
        ('July', 'July'),
        ('August', 'August'),
        ('September', 'September'),
        ('October', 'October'),
        ('November', 'November'),
        ('December', 'December'),
    ]
    flat = models.ForeignKey(Flat, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.CharField(max_length=20, choices=MONTH_CHOICES, default=timezone.now().strftime("%B"))
    status = models.CharField(max_length=10,choices=[('Paid', 'Paid'), ('Unpaid', 'Unpaid')],default='Unpaid')
    def __str__(self):
        return f"{self.flat.flat_no} - {self.month} - {self.status}"


class Expense(models.Model):
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.CharField(max_length=20, default=timezone.now().strftime("%B"))
    
    bill_photo = models.ImageField(upload_to='bills/', blank=True, null=True)

    def __str__(self):
        return f"{self.description} - {self.amount} - {self.month}"


class MonthlyReport(models.Model):
    month = models.CharField(max_length=20,unique=True, default=timezone.now().strftime("%B"))
    net_balance = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.month} - Balance: {self.net_balance}"