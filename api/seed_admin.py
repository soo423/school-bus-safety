"""첫 관리자 계정 생성:  python seed_admin.py
(/web/users 가 관리자 전용이라 첫 관리자는 스크립트로 만듭니다)
이메일·비밀번호는 ADMIN_EMAIL / ADMIN_PASSWORD 환경변수로 주거나, 없으면 실행할 때 입력받습니다."""
import getpass
import os

import bcrypt

from database.db_connection import SessionLocal
from database.orm import init_db
from models.models import User, UserRole

EMAIL = os.getenv("ADMIN_EMAIL") or input("관리자 이메일: ").strip()
PASSWORD = os.getenv("ADMIN_PASSWORD") or getpass.getpass("관리자 비밀번호: ")
if not EMAIL or not PASSWORD:
    raise SystemExit("관리자 이메일과 비밀번호를 입력해야 합니다 (ADMIN_EMAIL / ADMIN_PASSWORD 환경변수도 가능)")
NAME = "관리자"

init_db()
db = SessionLocal()
if db.query(User).filter(User.email == EMAIL).first():
    print("이미 존재합니다:", EMAIL)
else:
    hashed = bcrypt.hashpw(PASSWORD.encode(), bcrypt.gensalt()).decode()
    db.add(
        User(
            email=EMAIL,
            password_hash=hashed,
            name=NAME,
            role=UserRole.ADMIN,
            signup_method="ADMIN",
        )
    )
    db.commit()
    print("관리자 생성 완료:", EMAIL)
db.close()
