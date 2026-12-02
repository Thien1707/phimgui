"""Reset a PHIMHAY admin password using the MongoDB configured in .env."""

from getpass import getpass

import bcrypt
from flask import Flask

from backend.config import Config
from backend.extensions import init_mongo
from backend.models import User


def main() -> None:
    app = Flask("reset-admin-password")
    app.config.from_object(Config)
    init_mongo(app)

    email = input("Email admin: ").strip().lower()
    user = User.objects(email=email).first()
    if user is None:
        print("Khong tim thay email nay trong MongoDB dang duoc cau hinh.")
        print("Hay kiem tra email va MONGODB_URI/MONGODB_DB_NAME trong .env.")
        return
    if user.role != "admin":
        print(f"Da tim thay tai khoan, nhung role hien tai la: {user.role}.")
        print("Script khong tu nang quyen tai khoan.")
        return

    password = getpass("Mat khau moi (it nhat 8 ky tu): ")
    confirm = getpass("Nhap lai mat khau moi: ")
    if len(password) < 8:
        print("Mat khau can co it nhat 8 ky tu.")
        return
    if password != confirm:
        print("Hai mat khau khong khop.")
        return

    user.password_hash = bcrypt.hashpw(
        password.encode("utf-8"), bcrypt.gensalt(rounds=10)
    ).decode("utf-8")
    user.save()
    print("Da doi mat khau admin. Hay dang nhap lai.")


if __name__ == "__main__":
    main()
