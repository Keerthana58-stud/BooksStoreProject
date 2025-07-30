BOOK STORE PROJECT

---



Key functional requirements of our project



Project Name: Online Book Store

Project Features:



 	User Side/ Client side:

 		Browse book by category

 		Search a Book

 		view a book details

 		add to cart

 		Place a order

 	Admin Side:

 		Manage a Book(CRUB)

 		view orders

 		view sales analytics(total sales, revenue, top selling books)

---

requirements.txt



Django		# high level python framework

pillow		# used for image processing



---

Step 1: Create a Django project and app

Create Project cmd: django-admin startproject OnlineBookStore	#generates a new Django project named OnlineBookStore.

change the directory: cd OnlineBookStore	#Moves you into the newly created OnlineBookStore folder so you can run project commands (like creating apps, running the server, etc.).



Create the Project App: python manage.py startapp bookstore	#startapp bookstore creates a new app called bookstore.

Note: Add the bookstore to INSTALLED\_APPS in settings.py	#This tells Django to include your app (bookstore) in the project so its models, views, templates, and static files are recognized.



---

Step 2: set up in Models(models.py)





Run migrations:



model.py: create a model class

---

class Book(models.Model):   #Inherits from models.Model, meaning Django will map it to a database table (by default, bookstore\_book).

 

    title = models.CharField(max\_length=200)

    author = models.CharField(max\_length=100)

    price = models.DecimalField(max\_digits=6,decimal\_places=2)

    description = models.TextField()

    category = models.CharField(max\_length=100)

    stock = models.PositiveIntegerField()

    image = models.ImageField(upload\_to='book/',blank=True)



    def \_\_str\_\_(self):		#**Defines how the object will be shown when printed (e.g., in the Django admin panel). Instead of seeing Book object (1), you’ll see the book title.**

 	return self.title



class Order(models.Model): 	**#Django will map it to a database table (bookstore\_order if the app is bookstore).**





    book = models.ForeignKey(Book, on\_delete=models.CASCADE)	**#Creates a foreign key relationship to the Book model. Each order is linked to one book.**



**on\_delete=models.CASCADE: If a Book is deleted, its related orders will also be deleted automatically (cascading effect).**



    quantity = models.PositiveIntegerField() **#Stores how many copies of the book are ordered. Only allows non-negative integers (0, 1, 2…).**





    order\_date = models.DateTimeField(auto\_now\_add=True)	**#Stores the date and time when the order was created. auto\_now\_add=True → automatically sets the field to the current timestamp only when the object is first created.**



    def total\_Price(self):

        return self.book.price \* self.quantity  **#A method (not a database field).**



**Calculates the total price for the order by multiplying:**



**self.book.price → price of the book from the related Book model.**



**self.quantity → number of copies ordered.**









python manage.py makemigrations	#These files describe how Django should alter the database schema (e.g., create new tables).





python manage.py migrate #Applies those migration files to the actual database.





create a template folder in the OnlineBookStore/templates



and add to the settings.py in the TEMPLATES do this 'DIRS': \[os.path.join(BASE\_DIR,'templates')],



files in templates

analytics.html

base.html

book\_details.html

cart.html

index.html

---

Step 3: Create Views(views.py)



And in  the project's urls.py



Step 5: Templates and static files

step 6: create styles.css file

step 7" provided the path on the setting.py file

step 8: create your superuser(admin)

cmd: python manage.py createsuperuser





