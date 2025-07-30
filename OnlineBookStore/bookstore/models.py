from django.db import models


# Create your models here.
class Book(models.Model):   # #Inherits from models.Model, meaning Django will map it to a database table (by default, bookstore_book).
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6,decimal_places=2)
    description = models.TextField()
    category = models.CharField(max_length=100)
    stock = models.PositiveIntegerField()
    image = models.ImageField(upload_to='book/',blank=True)

    def __str__(self):
        return self.title ##Defines how the object will be shown when printed (e.g., in the Django admin panel). Instead of seeing Book object (1), you’ll see the book title.

class Order(models.Model):  ##Django will map it to a database table (bookstore_order if the app is bookstore).


    book = models.ForeignKey(Book, on_delete=models.CASCADE) ##Creates a foreign key relationship to the Book model. Each order is linked to one book.
#on_delete=models.CASCADE: If a Book is deleted, its related orders will also be deleted automatically (cascading effect).
    quantity = models.PositiveIntegerField()
    order_date = models.DateTimeField(auto_now_add=True)

    def total_price(self):
        return self.book.price * self.quantity  
    
    