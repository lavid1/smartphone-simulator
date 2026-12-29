# Defining Custom Exception Case

class StorageFullException(Exception):
    pass

class BatteryTooLowException(Exception):
    pass

class PhotoCountTooLowException(Exception):
    pass

class BookNotFoundException(Exception):
    pass

class BookAlreadyExistsException(Exception):
    pass

class Smartphone:
    
    def __init__(self, storage_capacity):
        self.storage_capacity = storage_capacity
        self.battery = 100
        self.battery_saver_mode = False
        
        self.photos_app = PhotosApp()
        self.bookindle_app = BookindleApp()
        
    def use_battery(self, amount):
        self.battery = max(0, self.battery - amount)
        
    def charge_battery(self):
        if self.battery == 100:
            return False

        if self.battery_saver_mode == False:
            self.battery = 100
        else:
            self.battery = 80

        return True
            
    def delete_photo(self):
        if self.photos_app.photo_quantity <= 0:
            raise PhotoCountTooLowException

        if self.battery < 2:
            raise BatteryTooLowException

        self.photos_app.delete_photo()
        self.use_battery(2)
        
    def calculate_total_storage_used(self):
        return self.photos_app.calculate_storage_used() + self.bookindle_app.calculate_storage_used()
        
    def calculate_storage_left(self):
        return self.storage_capacity - self.calculate_total_storage_used()
    
    def save_book(self, book_title):

        if self.battery < 2:
            raise BatteryTooLowException

        if book_title in self.bookindle_app.books_saved:
            raise BookAlreadyExistsException

        if self.calculate_total_storage_used() + (50 / 1024) >= self.storage_capacity:
            raise StorageFullException

        self.bookindle_app.save_book(book_title)
        self.use_battery(2)
        
    def delete_book(self, book_title):

        if self.battery < 2:
            raise BatteryTooLowException

        if book_title not in self.bookindle_app.books_saved:
            raise BookNotFoundException

        self.bookindle_app.delete_book(book_title)
        self.use_battery(2)
        
            
    def __str__(self):
        
        battery_saver_status = "Enabled"
        
        
        if self.battery_saver_mode == False:
            battery_saver_status = "Disabled"
            
        return(f"BnL Smartphone - Storage: {self.storage_capacity}GB, Battery: {self.battery}%, Battery Saver Mode: {battery_saver_status}")
    
    def take_photo(self):
        
        if self.battery < 2:
            raise BatteryTooLowException
        
        if self.calculate_total_storage_used() + (24 / 1024) < self.storage_capacity:
            self.photos_app.take_photo()
            self.use_battery(2)
        else:
            raise StorageFullException
    
            


class PhotosApp:

    def __init__(self):
        self.photo_quantity = 0
        
    def take_photo(self):
        self.photo_quantity = self.photo_quantity + 1
        
    def delete_photo(self):
        self.photo_quantity = self.photo_quantity - 1
        
    def calculate_storage_used(self):
        return (self.photo_quantity * 24) / 1024
        
    def __str__(self):
        return(f"Photos App - Photos: {self.photo_quantity}, Storage Used: {self.calculate_storage_used():.2f}GB")
    

        
class BookindleApp:
    
    def __init__(self):
        self.books_saved = set()
        
    def save_book(self, book_title):
        self.books_saved.add(book_title)
        
    def delete_book(self, book_title):

        if book_title not in self.books_saved:
            raise BookNotFoundException

        self.books_saved.remove(book_title)
            
    def calculate_storage_used(self):
        return (len(self.books_saved) * 50 ) / 1024
    
    
        
    def __str__(self):
        return(f"App Name: Bookindle App - Books : {len(self.books_saved)}, Storage used: {self.calculate_storage_used():.2f}GB")
    
# test functions    
    
def test_smartphone():
    
    phone = Smartphone(512)
    print(phone)
    print("Using 30% of battery...")
    phone.use_battery(30)
    print(phone)
    
    print("Enabling battery saver mode...")
    phone.battery_saver_mode = True
    phone.charge_battery()
    print(phone)
    print("")
    
test_smartphone()    
        
def test_photos_app():
    
    app = PhotosApp()
    
    print("Saving 5 photos...")
    
    for i in range(0,5):
        app.take_photo()
    print(app)
    
    print("Deleting 2 photos...")
    
    for i in range(0,2):
        app.delete_photo()
    print(app)
    print("")
    
test_photos_app()

def test_bookindle_app():
    
    app = BookindleApp()
    print(app)
    
    print("Saving 2 books...")
    
    app.save_book("Against Capitalist Education: What is Education for?")
    app.save_book("The Hungry Catepillar")
    
    print(app)
    
    print("Deleting 1 book...")
    
    app.delete_book("The Hungry Catepillar")
    print(app)
    
test_bookindle_app()