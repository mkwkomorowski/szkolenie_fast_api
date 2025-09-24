def get_item_by_id(items_list, item_id):
    return next((item for item in items_list if item["id"] == item_id), None)


def get_item_index_by_id(items_list, item_id):
    return next((i for i, item in enumerate(items_list) if item["id"] == item_id), None)


from passlib.context import CryptContext
from api.models import UserBody

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password_in_body(user_body: UserBody):
    user_body.password = pwd_context.hash(user_body.password)
    return user_body


def verify(raw_password: str, hashed_password: str):
    return pwd_context.verify(raw_password, hashed_password)