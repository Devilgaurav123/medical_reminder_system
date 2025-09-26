from django.db import models

class Medicine(models.Model):
    username = models.CharField(max_length=100, default='Unknown')
    password = models.CharField(max_length=100, default='password')
    shop_id = models.IntegerField(default=1)
    shop_name = models.CharField(max_length=100, default='Default Shop')
    location = models.CharField(max_length=100, default='Mumbai')
    medicine_id = models.CharField(max_length=20, default='MED001')
    name = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    quantity = models.IntegerField(default=0)
    expiry_date = models.DateField(default='2026-12-31')
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.name} ({self.company})"

class Sale(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity_sold = models.IntegerField()
    sale_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.quantity_sold > self.medicine.quantity:
            raise ValueError("Not enough stock available")
        self.medicine.quantity -= self.quantity_sold
        self.medicine.save()
        super().save(*args, **kwargs)
