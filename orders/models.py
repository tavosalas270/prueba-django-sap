from django.db import models
from users.models import Users

class Order(models.Model):
    """
    Represents the purchase orders
    
    Attributes:
        id (BigAutoField): The primary key for the Order instance.
        provider_id(IntegerField): Represent the provider extracted of sap service.
        order_date(DateField) : Date when was created the purchase order.
    """
    id = models.BigAutoField(primary_key=True)
    provider_id = models.IntegerField()
    order_date = models.DateField(auto_now_add=True)
    user = models.ForeignKey(Users, on_delete=models.CASCADE, related_name='orders')

    class Meta:
        """
        The Meta class provides additional options for the model.
        """
        db_table = "purchase_order"
        managed = True

class OrderItem(models.Model):
    """
    Represents the items of purchase orders
    
    Attributes:
        id (BigAutoField): The primary key for the OrderItem instance.
        order(ForeignKey): The foreign key to the associated Order object.
        product_name(CharField) : Name of order's product
        quantity(PositiveIntegerField) : Quantity of product selected
        price(DecimalField) : Price of product
    """
    id = models.BigAutoField(primary_key=True)
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        """
        The Meta class provides additional options for the model.
        """
        db_table = "purchase_order_item"
        managed = True