from tkinter import Tk, Label, Frame, Button, Entry, messagebox
from backend import Smartphone, StorageFullException, BatteryTooLowException, PhotoCountTooLowException, BookNotFoundException, BookAlreadyExistsException

class SmartphoneGUI:
    
    # Defining window properties
    
    def __init__(self):
        
        self.win = Tk()
        self.win.title("Smartphone")
        self.win.geometry("380x400")
        self.main_frame = Frame(self.win)
        self.main_frame.grid(row=0, column=0)
        
        # Using frames to organise different apps
        
        self.smartphone_frame = Frame(self.main_frame)
        self.smartphone_frame.grid(row=0, column=0, sticky="w")
        
        self.photosApp_frame = Frame(self.main_frame)
        self.photosApp_frame.grid(row=1, column=0, sticky="w")
        
        self.bookindleApp_frame = Frame(self.main_frame)
        self.bookindleApp_frame.grid(row=2, column=0, sticky="w")
        
        self.smartphone = Smartphone(512)        
        
    def run(self):
        self.create_widgets()
        self.win.mainloop()
        
        # Handles taking a photo
        
    def handle_take_photo(self):
        
        try:
            self.smartphone.take_photo()
            messagebox.showinfo("Success", "Photo taken successfully.")
        except BatteryTooLowException:
            messagebox.showerror("Error", "Battery is too low to take a photo.")
        except StorageFullException:
            messagebox.showerror("Error", "Storage is full. Cannot take a photo.")
            
        # Updating the GUI

        self.numberOfPhotosValue.config(text=self.smartphone.photos_app.photo_quantity)
        self.batteryValue.config(text=str(self.smartphone.battery) + "%")
        self.storageLeftValue.config(
            text=f"{self.smartphone.calculate_storage_left():.2f} GB"
        )
        self.photosStorageUsedValue.config(
            text=f"{self.smartphone.photos_app.calculate_storage_used():.2f} GB"
        )
        
        # Handles deleting a photo
        
    def handle_delete_photo(self):

        try:
            self.smartphone.delete_photo()
            messagebox.showinfo("Success", "Photo deleted successfully.")
        except BatteryTooLowException:
            messagebox.showerror("Error", "Battery is too low to delete a photo.")
        except PhotoCountTooLowException:
            messagebox.showerror("Error", "There are no photos to delete.")
            
            # Updating the GUI

        self.numberOfPhotosValue.config(text=self.smartphone.photos_app.photo_quantity)
        self.batteryValue.config(text=str(self.smartphone.battery) + "%")
        self.storageLeftValue.config(
            text=f"{self.smartphone.calculate_storage_left():.2f} GB"
        )
        self.photosStorageUsedValue.config(
            text=f"{self.smartphone.photos_app.calculate_storage_used():.2f} GB"
        )
    
    def handle_save_book(self):
        
        title = self.bookTitleEntry.get()

        try:
            self.smartphone.save_book(title)
            messagebox.showinfo("Success", "Book saved successfully.")
        except BatteryTooLowException:
            messagebox.showerror("Error", "Battery is too low to save a book.")
        except StorageFullException:
            messagebox.showerror("Error", "Storage is full. Cannot save book.")
        except BookAlreadyExistsException:
            messagebox.showerror("Error", "Book already exists in library.")

        self.numberOfBooksValue.config(
            text=len(self.smartphone.bookindle_app.books_saved)
        )
        self.batteryValue.config(text=str(self.smartphone.battery) + "%")
        self.storageLeftValue.config(
            text=f"{self.smartphone.calculate_storage_left():.2f} GB"
        )
        self.bookStorageUsedValue.config(
            text=f"{self.smartphone.bookindle_app.calculate_storage_used():.2f} GB"
        )
        
    def handle_delete_book(self):

        title = self.deleteBookTitleEntry.get()

        try:
            self.smartphone.delete_book(title)
            messagebox.showinfo("Success", "Book deleted successfully.")
        except BatteryTooLowException:
            messagebox.showerror("Error", "Battery is too low to delete a book.")
        except BookNotFoundException:
            messagebox.showerror("Error", "Book doesn't exist in library.")

        self.numberOfBooksValue.config(
            text=len(self.smartphone.bookindle_app.books_saved)
        )
        self.batteryValue.config(text=str(self.smartphone.battery) + "%")
        self.storageLeftValue.config(
            text=f"{self.smartphone.calculate_storage_left():.2f} GB"
        )
        self.bookStorageUsedValue.config(
            text=f"{self.smartphone.bookindle_app.calculate_storage_used():.2f} GB"
        )
            

    def handle_charge_battery(self):
        
        charged = self.smartphone.charge_battery()
        self.batteryValue.config(text=str(self.smartphone.battery) + "%")

        if charged:
            messagebox.showinfo("Success", "Battery charged successfully.")
        else:
            messagebox.showerror("Error", "Cannot charge battery; battery already full.")
        
    def handle_toggle_battery_saver(self):

        self.smartphone.battery_saver_mode = not self.smartphone.battery_saver_mode

        if self.smartphone.battery_saver_mode:
            self.batterySaverModeValue.config(text="Enabled")
        else:
            self.batterySaverModeValue.config(text="Disabled")
        
        
        
    def create_widgets(self):
        
        # smartphone_frame
        #
        # Text widgets for smartphone 
        
        BnLSmartphone = Label(
            self.smartphone_frame,
            text = "BnL Smartphone"
            )
        BnLSmartphone.grid(row=0, column=0, padx=10, pady=0, sticky="w")
        
        storageCapacity = Label(
            self.smartphone_frame,
            text = "512GB"
            )
        storageCapacity.grid(row=1, column=1, padx=0, pady=0, sticky="w")
        
        storageCapacityValue = Label(
            self.smartphone_frame,
            text = "Storage Capacity:"
            )
        storageCapacityValue.grid(row=1, column=0, padx=10, pady=0, sticky="w")
        
        battery = Label(
            self.smartphone_frame,
            text = "Battery:"
            )
        battery.grid(row=2, column=0, padx=10, pady=0, sticky="w")
        
        self.batteryValue = Label(
            self.smartphone_frame,
            text = f"{self.smartphone.battery}%"
            )
        self.batteryValue.grid(row=2, column=1, padx=0, pady=0, sticky="w")
        
        batterySaverMode = Label(
            self.smartphone_frame,
            text = "Battery Saver Mode:"
            )
        batterySaverMode.grid(row=3, column=0, padx=10, pady=0, sticky="w")
        
        self.batterySaverModeValue = Label(
            self.smartphone_frame,
            text = "Disabled"
            )
        self.batterySaverModeValue.grid(row=3, column=1, padx=0, pady=0, sticky="w")
        
        storageLeft = Label(
            self.smartphone_frame,
            text = "Storage Left:"
            )
        storageLeft.grid(row=4, column=0, padx=10, pady=0, sticky="w")
        
        self.storageLeftValue = Label(
            self.smartphone_frame,
            text=f"{self.smartphone.calculate_storage_left():.2f} GB"
        )
        self.storageLeftValue.grid(row=4, column=1, padx=0, pady=0, sticky="w")
        
        #
        # Buttons for smratphone
        #
        
        button_Toggle_Battery_Saver = Button(
            self.smartphone_frame,
            text="Toggle Battery Saver",
            command=self.handle_toggle_battery_saver
            )
        button_Toggle_Battery_Saver.grid(row=5, column=0, padx=10, pady=0, sticky="w")
        
        button_Charge_Battery = Button(
            self.smartphone_frame,
            text="Charge Battery",
            command=self.handle_charge_battery
            )
        button_Charge_Battery.grid(row=5, column=1, padx=0, pady=0, sticky="w")
        
        # photosApp_frame
        #
        # Text Widgets
        
        photosApp = Label(
            self.photosApp_frame,
            text = "Photos App"
            )
        photosApp.grid(row=0, column=0, padx=10, pady=(5,0), sticky="w")
        
        numberOfPhotos = Label(
            self.photosApp_frame,
            text = "Number of Photos:"
            )
        numberOfPhotos.grid(row=1, column=0, padx=10, pady=0, sticky="w")
        
        self.numberOfPhotosValue = Label(
            self.photosApp_frame,
            text = self.smartphone.photos_app.photo_quantity
            )
        self.numberOfPhotosValue.grid(row=1, column=1, padx=0, pady=0, sticky="w")
        
        storageUsed = Label(
            self.photosApp_frame,
            text = "Storage Used:"
            )
        storageUsed.grid(row=2, column=0, padx=10, pady=0, sticky="w")
        
        self.photosStorageUsedValue = Label(
            self.photosApp_frame,
            text=str(self.smartphone.photos_app.calculate_storage_used()) + " GB"
            )
        self.photosStorageUsedValue.grid(row=2, column=1, padx=0, pady=0, sticky="w")
        
        #
        # Buttons for photosApp
        #
        
        button_Take_Photo = Button(
            self.photosApp_frame,
            text = "Take Photo",
            command = self.handle_take_photo
            )
        button_Take_Photo.grid(row=3, column=0, padx=10, pady=0, sticky="w")
        
        
        button_Delete_Photo = Button(
            self.photosApp_frame,
            text = "Delete Photo",
            command = self.handle_delete_photo
            )
        button_Delete_Photo.grid(row=3, column=1, padx=10, pady=0, sticky="w")
        
        # bookindle_App_frame
        #
        # Text widgets
        
        BookindleApp = Label(
            self.bookindleApp_frame,
            text = "Bookindle App"
            )
        BookindleApp.grid(row=0, column=0, padx=10, pady=(5,0), sticky="w")
        
        numberOfBooks = Label(
            self.bookindleApp_frame,
            text = "Number of Books:"
            )
        numberOfBooks.grid(row=1, column=0, padx=10, pady=0, sticky="w")
        
        self.numberOfBooksValue = Label(
            self.bookindleApp_frame,
            text=len(self.smartphone.bookindle_app.books_saved)
            )
        self.numberOfBooksValue.grid(row=1, column=1, padx=0, pady=0, sticky="w")
        
        storageUsed = Label(
            self.bookindleApp_frame,
            text = "Storage Used:"
            )
        storageUsed.grid(row=2, column=0, padx=10, pady=0, sticky="w")
        
        self.bookStorageUsedValue = Label(
            self.bookindleApp_frame,
            text=f"{self.smartphone.bookindle_app.calculate_storage_used():.2f} GB"
            )
        
        self.bookStorageUsedValue.grid(row=2, column=1, padx=0, pady=0, sticky="w")
        
        # Buttons for bookindle App
        
        button_Save_Book = Button(
            self.bookindleApp_frame,
            text="Save Book",
            command=self.handle_save_book
            )
        button_Save_Book.grid(row=3, column=1, padx=0, pady=0, sticky="w")
        
        button_Delete_Book = Button(
            self.bookindleApp_frame,
            text="Delete Book",
            command=self.handle_delete_book
            )
        button_Delete_Book.grid(row=4, column=1, padx=0, pady=5, sticky="w")
        
        #
        # Entry Widget for bookindle App
        #
        
        self.bookTitleEntry = Entry(
            self.bookindleApp_frame,
            width = 30
        )
        self.bookTitleEntry.grid(row=3, column=0, padx=10, pady=0, sticky="w")
        self.bookTitleEntry.insert(0, "Write the book title here")
        
        self.deleteBookTitleEntry = Entry(
            self.bookindleApp_frame,
            width = 30
        )
        self.deleteBookTitleEntry.grid(row=4, column=0, padx=10, pady=5, sticky="w")
        self.deleteBookTitleEntry.insert(0, "Write the book title here")
        
        
        
def main():
    Smartphone = SmartphoneGUI()
    Smartphone.run()
    
main()