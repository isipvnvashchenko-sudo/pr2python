import pickle

class Book:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author
        self.__status = "доступна"
    

    def get_title(self): return self.__title
    def get_author(self): return self.__author
    def get_status(self): return self.__status
    def set_status(self, status): self.__status = status
    
    def get_info(self): return f"{self.__title}|{self.__author}|{self.__status}"
    
    def display(self):
        status = "доступна" if self.__status == "доступна" else "выдана"
        return f"'{self.__title}' - {self.__author} ({status})"


class Person:
    def __init__(self, name):
        self.__name = name
    
    def get_name(self): return self.__name
    
    
    def get_role(self): return "Человек"
    def get_info(self): return self.__name

class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self.__books = []
    
    def get_books(self): return self.__books.copy()
    def add_book(self, book): self.__books.append(book)
    def remove_book(self, book): 
        if book in self.__books: self.__books.remove(book)
    
    
    def get_role(self): return "Пользователь"
    def get_info(self): 
        books = ", ".join(self.__books) if self.__books else "нет"
        return f"{self.get_name()} | Книги: {books}"

class Librarian(Person):
    def get_role(self): return "Библиотекарь"
    def get_info(self): return f"{self.get_name()} (библиотекарь)"

class Library:
    def __init__(self):
        self.__books = []
        self.__users = []
        self.__librarians = []
        self.__current_user = None
        self.load_data()
    

    def load_data(self):
        try:
            with open("library_data.pkl", "rb") as f:
                self.__books, self.__users, self.__librarians = pickle.load(f)
        except FileNotFoundError:
            self.__books = []
            self.__users = []
            self.__librarians = [Librarian("Анна")]
        self.__current_user = None
    
    def save_data(self):
        with open("library_data.pkl", "wb") as f:
            pickle.dump((self.__books, self.__users, self.__librarians), f)
    
    
    def add_book(self):
        print("\n--- ДОБАВЛЕНИЕ КНИГИ ---")
        title = input("Название: ")
        author = input("Автор: ")
        self.__books.append(Book(title, author))
        self.save_data()
        print(f" Книга '{title}' добавлена")
    
    def remove_book(self):
        print("\n--- УДАЛЕНИЕ КНИГИ ---")
        self.show_all_books()
        if not self.__books: return
        
        try:
            num = int(input("Номер книги: ")) - 1
            if 0 <= num < len(self.__books):
                if self.__books[num].get_status() == "выдана":
                    print(" Нельзя удалить выданную книгу!")
                else:
                    book = self.__books.pop(num)
                    self.save_data()
                    print(f" Книга '{book.get_title()}' удалена")
        except: print(" Ошибка ввода")
    
    def register_user(self):
        print("\n--- РЕГИСТРАЦИЯ ПОЛЬЗОВАТЕЛЯ ---")
        name = input("Имя пользователя: ")
        
        
        for user in self.__users:
            if user.get_name() == name:
                print("✗ Пользователь уже существует!")
                return
        
        self.__users.append(User(name))
        self.save_data()
        print(f" Пользователь '{name}' зарегистрирован")
    
    def show_all_users(self):
        print("\n--- СПИСОК ПОЛЬЗОВАТЕЛЕЙ ---")
        if not self.__users:
            print("Нет зарегистрированных пользователей")
        else:
            for i, user in enumerate(self.__users, 1):
                print(f"{i}. {user.get_info()}")
    
    def show_all_books(self):
        print("\n--- ВСЕ КНИГИ ---")
        if not self.__books:
            print("В библиотеке нет книг")
        else:
            for i, book in enumerate(self.__books, 1):
                print(f"{i}. {book.display()}")
    
    
    def show_available_books(self):
        print("\n--- ДОСТУПНЫЕ КНИГИ ---")
        available = [b for b in self.__books if b.get_status() == "доступна"]
        if not available:
            print("Нет доступных книг")
            return []
        else:
            for i, book in enumerate(available, 1):
                print(f"{i}. '{book.get_title()}' - {book.get_author()}")
            return available
    
    def take_book(self):
        if not isinstance(self.__current_user, User):
            print(" Войдите как пользователь!")
            return
        
        print("\n--- ВЗЯТЬ КНИГУ ---")
        available = self.show_available_books()
        if not available: return
        
        try:
            num = int(input("Номер книги: ")) - 1
            if 0 <= num < len(available):
                book = available[num]
                book.set_status("выдана")
                self.__current_user.add_book(book.get_title())
                self.save_data()
                print(f" Вы взяли книгу '{book.get_title()}'")
            else: print(" Неверный номер")
        except: print(" Ошибка ввода")
    
    def return_book(self):
        if not isinstance(self.__current_user, User):
            print(" Войдите как пользователь!")
            return
        
        print("\n--- ВЕРНУТЬ КНИГУ ---")
        user_books = self.__current_user.get_books()
        if not user_books:
            print("У вас нет взятых книг")
            return
        
        for i, title in enumerate(user_books, 1):
            print(f"{i}. {title}")
        
        try:
            num = int(input("Номер книги: ")) - 1
            if 0 <= num < len(user_books):
                title = user_books[num]
                
                
                for book in self.__books:
                    if book.get_title() == title:
                        book.set_status("доступна")
                        break
                
                self.__current_user.remove_book(title)
                self.save_data()
                print(f" Книга '{title}' возвращена")
        except: print(" Ошибка ввода")
    
    def show_my_books(self):
        if not isinstance(self.__current_user, User):
            print(" Войдите как пользователь!")
            return
        
        print(f"\n--- КНИГИ {self.__current_user.get_name()} ---")
        books = self.__current_user.get_books()
        if not books:
            print("У вас нет взятых книг")
        else:
            for i, title in enumerate(books, 1):
                print(f"{i}. {title}")
    
    
    def login_librarian(self):
        print("\n--- ВХОД БИБЛИОТЕКАРЯ ---")
        name = input("Имя: ")
        for lib in self.__librarians:
            if lib.get_name() == name:
                self.__current_user = lib
                print(f" Добро пожаловать, {name}!")
                return True
        print(" Библиотекарь не найден!")
        return False
    
    def login_user(self):
        print("\n--- ВХОД ПОЛЬЗОВАТЕЛЯ ---")
        name = input("Имя: ")
        for user in self.__users:
            if user.get_name() == name:
                self.__current_user = user
                print(f" Добро пожаловать, {name}!")
                return True
        print(" Пользователь не найден! Обратитесь к библиотекарю для регистрации.")
        return False
    
    def logout(self):
        if self.__current_user:
            print(f" До свидания, {self.__current_user.get_name()}!")
            self.__current_user = None


def main():
    lib = Library()
    
    while True:
        print("\n" + "="*40)
        print("           БИБЛИОТЕЧНАЯ СИСТЕМА")
        print("="*40)
        print("1. Войти как библиотекарь")
        print("2. Войти как пользователь")
        print("3. Выход")
        print("="*40)
        
        choice = input("Выберите действие: ")
        
        if choice == "1":
            if lib.login_librarian():
                while True:
                    print("\n--- МЕНЮ БИБЛИОТЕКАРЯ ---")
                    print("1. Добавить книгу")
                    print("2. Удалить книгу")
                    print("3. Зарегистрировать пользователя")
                    print("4. Список всех пользователей")
                    print("5. Список всех книг")
                    print("6. Выйти")
                    
                    action = input("Выберите действие: ")
                    
                    if action == "1": lib.add_book()
                    elif action == "2": lib.remove_book()
                    elif action == "3": lib.register_user()
                    elif action == "4": lib.show_all_users()
                    elif action == "5": lib.show_all_books()
                    elif action == "6": lib.logout(); break
                    else: print(" Неверный выбор!")
        
        elif choice == "2":
            if lib.login_user():
                while True:
                    print("\n--- МЕНЮ ПОЛЬЗОВАТЕЛЯ ---")
                    print("1. Доступные книги")
                    print("2. Взять книгу")
                    print("3. Вернуть книгу")
                    print("4. Мои книги")
                    print("5. Выйти")
                    
                    action = input("Выберите действие: ")
                    
                    if action == "1": lib.show_available_books()
                    elif action == "2": lib.take_book()
                    elif action == "3": lib.return_book()
                    elif action == "4": lib.show_my_books()
                    elif action == "5": lib.logout(); break
                    else: print(" Неверный выбор!")
        
        elif choice == "3":
            lib.save_data()
            print("\n Данные сохранены. До свидания!")
            break
        else:
            print(" Неверный выбор!")

if __name__ == "__main__":
    main()
