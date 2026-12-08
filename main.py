
# SINGLETON PATTERN
class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            print("Logger instance created")
        return cls._instance

    def log(self, message):
        print("[LOG]:", message)


# FACTORY PATTERN
class EmailNotification:
    def send(self, message):
        print("Email Notification:", message)


class SMSNotification:
    def send(self, message):
        print("SMS Notification:", message)


class NotificationFactory:
    @staticmethod
    def create_notification(notification_type):
        if notification_type == "email":
            return EmailNotification()
        elif notification_type == "sms":
            return SMSNotification()
        else:
            raise ValueError("Invalid notification type")


# OBSERVER PATTERN
class User:
    def __init__(self, name):
        self.name = name

    def update(self, message):
        print(f"{self.name} received: {message}")


class NotificationManager:
    def __init__(self):
        self.observers = []

    def subscribe(self, observer):
        self.observers.append(observer)

    def notify_all(self, message):
        for observer in self.observers:
            observer.update(message)


# MAIN PROGRAM
if __name__ == "__main__":

    print("\n--- SINGLETON PATTERN ---")
    logger1 = Logger()
    logger2 = Logger()
    logger1.log("Application started")
    print("Same Logger instance:", logger1 is logger2)

    print("\n--- FACTORY PATTERN ---")
    email = NotificationFactory.create_notification("email")
    email.send("Welcome to our application!")

    sms = NotificationFactory.create_notification("sms")
    sms.send("Your OTP is 1234")

    print("\n--- OBSERVER PATTERN ---")
    manager = NotificationManager()

    manager.subscribe(User("Monika"))
    manager.subscribe(User("Rahul"))
    manager.subscribe(User("Priya"))

    manager.notify_all("New notification available!")

    print("\nAll design patterns executed successfully!")
