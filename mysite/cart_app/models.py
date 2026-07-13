from django.db import models



class Cart(models.Model):
    user = models.IntegerField()

    def __str__(self):
        return f'{self.user}'

    # def get_total_price(self):
    #     return sum([i.get_total_price() for i in self.items.all()])


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.IntegerField()
    quantity = models.PositiveBigIntegerField(default=1)

    def __str__(self):
        return f'{self.product},{self.quantity}'

    # def get_total_price(self):
    #     return self.quantity * self.product.price

# Create your models here.
