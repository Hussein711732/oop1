class Book:
    def __init__(self, title, author, year, price):
        self.title = title
        self.author = author
        self.year = year
        self.price = price

    
        
    def display_info(self):
        print(" Title:", self.title)
        print(" Author:", self.author)
        print(" Year:", self.year)
        print(" Price:", self.price, "$")


     
    def discount(self, percent):   #داله الخصم
        self.price -= self.price * (percent / 100)
        
        print(f" A discount of a percentage has been applied   {percent}٪.  The new price: {self.price} $")
        #المبلغ بعد الخصم



 
book1 = Book("python" , "Hussein" ,2025 ,100)

book1.display_info()     
book1.discount(17.87)    #نسبه الخصم 
book1.display_info()




