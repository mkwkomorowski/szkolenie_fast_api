from fastapi import APIRouter, HTTPException, status, Response
from fastapi.responses import JSONResponse

from api.models import UserBody, UserResponse, GetSingleUserResponse, GetAllUsersResponse, PostUserResponse
from api.utils import get_item_by_id, get_item_index_by_id


users = [
    {"id": 1, 'username': 'Marcin', 'password': 'blablabla', 'is_admin': True},
    {"id": 2,'username': 'Michal', 'password': 'blablabal2', 'is_admin': False},
]



router = APIRouter()

@router.get("/users", tags=["users"], response_model=GetAllUsersResponse)
def get_users():
    response_users_data = [
        UserResponse(
            user_id=user['id'],
            username=user['username'],
            password=user['password'],
            is_admin=user['is_admin'],
        )
        for user in users
    ]
    return {'result': response_users_data}


@router.get("/users/{user_id}", tags=["users"], response_model=GetSingleUserResponse)
def get_user_by_id(user_id: int):
    target_user = get_item_by_id(users, user_id)
    if not target_user:
        message = {'error': f'User with id {user_id} not found'}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=message)

    response_user = UserResponse(
        user_id=target_user['id'],
        username=target_user['username'],
        password=target_user['password'],
        is_admin=target_user['is_admin'],
    )
    return {"result": response_user}


@router.post("/users", tags=["users"], status_code=status.HTTP_201_CREATED,
             response_model=PostUserResponse)
def create_user(body: UserBody):
    new_user: dict = body.model_dump()
    new_user_id: int = max(user['id'] for user in users) + 1
    new_user['id'] = new_user_id
    users.append(new_user)

    response_new_user = UserResponse(
        user_id=new_user['id'],
        username=new_user['username'],
        password=new_user['password'],
        is_admin=new_user['is_admin'],
    )

    return PostUserResponse(message='New User created!',
                            details=response_new_user)


@router.delete("/users/{user_id}", tags=["users"])
def delete_user_by_id(user_id: int):
    target_index = get_item_index_by_id(users, user_id)
    if target_index is None:
        message = {'error': f'User with id {user_id} not found'}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=message)
    users.pop(target_index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/users/{user_id}", tags=["users"])
def update_user(user_id: int, body: UserBody):
    target_index = get_item_index_by_id(users, user_id)

    if target_index is None:
        message = {'error': f'User with id {user_id} does not exist'}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=message)

    updated_user = body.model_dump()
    updated_user['id'] = user_id
    users[target_index] = updated_user

    message = {'message': f'User with {user_id} updated!',
               'new_value': updated_user}
    return JSONResponse(status_code=status.HTTP_200_OK, content=message)