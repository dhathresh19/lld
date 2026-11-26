import threading

class DatabaseConnection:
    __instance = None
    __lock = threading.Lock()

    def __new__(cls):
        if cls.__instance is None:
            with cls.__lock:
                if cls.__instance is None:
                    cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self):
        if hasattr(DatabaseConnection, "_exits"):
            return 
        DatabaseConnection._exits = True

    def connect(self):
        print("Database connected!!")