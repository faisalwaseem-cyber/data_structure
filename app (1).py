import os
import tkinter as tk
from tkinter import scrolledtext


def encrypt(text):
    r = ""
    for c in text:
        r += chr(ord(c) + 1)
    return r

def decrypt(text):
    r = ""
    for c in text:
        r += chr(ord(c) - 1)
    return r


def is_valid_name(name):
    # Name must contain only letters and spaces
    return name.replace(" ", "").isalpha() and len(name.strip()) > 0


def is_valid_email(email):
    # Must contain exactly one @ and at least one . after @
    if "@" not in email or email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if local == "" or domain == "":
        return False
    if "." not in domain:
        return False
    return True


class Contact:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = encrypt(email)
        self.address = encrypt(address)

    def update(self, name=None, phone=None, email=None, address=None):
        if name:
            self.name = name
        if phone:
            self.phone = phone
        if email:
            self.email = encrypt(email)
        if address:
            self.address = encrypt(address)

    def __str__(self):
        return (
            f"Name: {self.name}\n"
            f"Phone: {self.phone}\n"
            f"Email: {decrypt(self.email)}\n"
            f"Address: {decrypt(self.address)}"
        )

    def to_line(self):
        return self.name + "," + self.phone + "," + self.email + "," + self.address + "\n"

    @staticmethod
    def from_line(line):
        parts = line.strip().split(",")
        c = Contact(parts[0], parts[1], "", "")
        c.email = parts[2]
        c.address = parts[3]
        return c


class ContactBook:
    def __init__(self, filename="contact.txt"):
        self.filename = filename
        self.contacts = []
        self.load()

    def load(self):
        if os.path.exists(self.filename):
            f = open(self.filename, "r")
            for line in f:
                self.contacts.append(Contact.from_line(line))
            f.close()

    def save(self):
        f = open(self.filename, "w")
        for c in self.contacts:
            f.write(c.to_line())
        f.close()

    def add(self, c):
        for x in self.contacts:
            if x.phone == c.phone:
                return False
        self.contacts.append(c)
        return True

    def search(self, phone):
        for c in self.contacts:
            if c.phone == phone:
                return c
        return None

    def delete(self, phone):
        for c in self.contacts:
            if c.phone == phone:
                self.contacts.remove(c)
                return True
        return False

    def update(self, phone, new_name=None, new_phone=None, new_email=None, new_address=None):
        c = self.search(phone)
        if not c:
            return False
        if new_name:
            c.name = new_name
        if new_phone:
            for x in self.contacts:
                if x.phone == new_phone:
                    return False
            c.phone = new_phone
        if new_email:
            c.email = encrypt(new_email)
        if new_address:
            c.address = encrypt(new_address)
        return True

    def sort_name(self):
        self.contacts.sort(key=lambda x: x.name.lower())
        return self.contacts

    def sort_phone(self):
        # Sort by phone number using built-in sort
        self.contacts.sort(key=lambda x: x.phone)
        return self.contacts


def open_gui_view(book):
    win = tk.Tk()
    win.title("Contact Book")

    text = scrolledtext.ScrolledText(win, width=60, height=25)
    text.pack()

    for c in book.sort_name():
        text.insert(tk.END, str(c) + "\n" + "-" * 40 + "\n")

    text.config(state='disabled')
    win.mainloop()


def menu():
    book = ContactBook()

    while True:
        print("\n1. Add Contact")
        print("2. View Contacts (Sorted by Name)")
        print("3. View Contacts (Tkinter)")
        print("4. View Contacts (Sorted by Phone)")
        print("5. Search Contact")
        print("6. Update Contact")
        print("7. Delete Contact")
        print("8. Save & Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            n = input("Name: ")
            if not is_valid_name(n):
                print("Invalid name! Name must contain only letters and spaces.")
                continue

            p = input("Phone: ")
            if len(p) < 7 or len(p) > 15 or not p.isdigit():
                print("Phone must be 7–15 digits.")
                continue

            e = input("Email: ")
            if not is_valid_email(e):
                print("Invalid email! Must be in format example@domain.com")
                continue

            a = input("Address: ")

            if book.add(Contact(n, p, e, a)):
                print("Contact Added")
            else:
                print("Phone already exists")

        elif ch == "2":
            for c in book.sort_name():
                print(c)
                print("-" * 30)

        elif ch == "3":
            open_gui_view(book)

        elif ch == "4":
            for c in book.sort_phone():
                print(c)
                print("-" * 30)

        elif ch == "5":
            p = input("Phone to search: ")
            c = book.search(p)
            if c:
                print(c)
            else:
                print("Not Found")

        elif ch == "6":
            p = input("Phone to update: ")

            nn = input("New Name (blank skip): ")
            if nn != "" and not is_valid_name(nn):
                print("Invalid name! Name must contain only letters and spaces.")
                continue
            if nn == "": nn = None

            np = input("New Phone (blank skip): ")
            if np != "" and (len(np) < 7 or len(np) > 15 or not np.isdigit()):
                print("Phone must be 7–15 digits.")
                continue
            if np == "": np = None

            ne = input("New Email (blank skip): ")
            if ne != "" and not is_valid_email(ne):
                print("Invalid email! Must be in format example@domain.com")
                continue
            if ne == "": ne = None

            na = input("New Address (blank skip): ")
            if na == "": na = None

            if book.update(p, nn, np, ne, na):
                print("Updated")
            else:
                print("Update Failed")

        elif ch == "7":
            p = input("Phone to delete: ")
            if book.delete(p):
                print("Deleted")
            else:
                print("Not found")

        elif ch == "8":
            book.save()
            print("Saved. Exiting...")
            break

        else:
            print("Invalid Choice")

menu()
