import logging

logging.basicConfig(
    level=logging.INFO,
    filename="logs.log",
    filemode="a",
    format="%(asctime)s - %(message)s",
    encoding="utf-8"
)


def check_errors(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logging.error(f"Помилка: {e}")

    return wrapper


class Human:
    def __init__(self, name):
        self.name = name
        logging.info("--- Новий день ---")

    @check_errors
    def do_action(self, action):
        if action == "relax":
            logging.info(f"{self.name} відпочиває")
        elif action == "walk":
            logging.info(f"{self.name} гуляє")
        elif action == "fail":

            x = 10 / 0


person = Human("Олексій")
person.do_action("relax")
person.do_action("walk")
person.do_action("fail")