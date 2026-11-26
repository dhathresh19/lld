from abc import ABC, abstractmethod

class Logistics(ABC):
    @abstractmethod
    def send(self):
        pass

class Road(Logistics):
    def send(self):
        print("send by road!!")

class Air(Logistics):
    def send(self):
        print("send by air!!")

class LosgisticsFactory:
    @staticmethod
    def get_instance(mode: str) -> Logistics:
        if mode.lower() == "air":
            return Air()
        elif mode.lower() == 'road':
            return Road()
        else:
            raise ValueError("No such service exists!!")

class LogisticsService:
    def send(self, mode):
        logistic_service = LosgisticsFactory.get_instance(mode=mode)
        logistic_service.send()

if __name__ == "__main__":
    service = LogisticsService()
    service.send("air")
    service.send("ROAD")
    service.send('val')