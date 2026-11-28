# Singleton Pattern - it ensures a class has only one instance

# Eager Loading - thread safe
import threading
class SingletonEager:
    __instance = None
    __lock = threading.Lock()

    def __init__(self):
        pass

    @classmethod
    def initialize(cls):
        with cls.__lock:
            if cls.__instance is None:
                cls.__instance = cls()

    @staticmethod
    def getInstance():
        return SingletonEager.__instance

SingletonEager.initialize()

# Lazy Loading
class SingletonLazy:
    __instance = None

    def __init__(self):
        if SingletonLazy.__instance is not None:
            raise Exception("This is a singleton class!!")
        SingletonLazy.__instance = self

    @staticmethod
    def getInstance():
        if SingletonLazy.__instance is None:
            SingletonLazy()
        return SingletonLazy.__instance
# but this is not thead safe. So to make lazy loading thread safe we have few methods

import threading
class SingletonLazyThreadSafe:
    __instance = None
    __lock = threading.Lock()

    def __init__(self):
        if SingletonLazyThreadSafe.__instance is not None:
            raise Exception("This is a singleton class!!")
        SingletonLazyThreadSafe.__instance = self

    # 1. Synchronization
    @classmethod            # you can use static method as well like the above class
    def getInsatnce(cls):
        with cls.__lock:
            if cls.__instance is None:
                SingletonLazyThreadSafe()
            return cls.__instance

    # 2. Double Checked Locking
    @classmethod
    def getInstance2(cls):
        if cls.__instance is None:
            with cls.__lock:
                if cls.__instance is None:
                    SingletonLazyThreadSafe()
        return cls.__instance

import threading
class SingletonLazyUsingNew:
    __instance = None
    __lock = threading.Lock()

    def __new__(cls):
        if cls.__instance is None:
            with cls.__lock:
                if cls.__instance is None:
                    cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self):
        pass
    