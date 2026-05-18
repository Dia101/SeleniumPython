import os
from data.user import User
from dotenv import load_dotenv

load_dotenv()


class UserFactory:
    @staticmethod
    def admin():
        email = os.getenv("SKYREXIO_EMAIL")
        password = os.getenv("SKYREXIO_PASSWORD")

        if not email or not password:
            raise ValueError("Ошибка в .env, не найден SKYREXIO_EMAIL или SKYREXIO_PASSWORD. ")

        return User(email=email, password=password)

    @staticmethod
    def invalid_user():
        return User(email="wrong@mail.ru", password="wrong_password")

    @staticmethod
    def locked():
        return User(email="<EMAIL>", password="<PASSWORD>", role="no_pass")
