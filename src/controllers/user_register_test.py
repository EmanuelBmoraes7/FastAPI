import pytest
from src.errors.types.http_bad_request_error import HttpBadRequestError
from .user_register import UserRegister


class UserRepositoryMock:
    def __init__(self):
        self.insert_user_att = {}

    async def insert_user(self,user_data:dict):
        self.insert_user_att["user_data"] = user_data


@pytest.mark.asyncio
async def test_register_user():
    user_repository = UserRepositoryMock()
    user_register = UserRegister(user_repository)

    user_data = {
        "user_name":"Maria silva",
        "age":32,
        "uf":"MG"
    }

    response = await user_register.register_user(user_data)
  
    assert user_repository.insert_user_att["user_data"] == user_data

    assert response ["type"] == "USERS"
    assert response ["count"] == 1
    assert response ["attributes"] == user_data


@pytest.mark.asyncio
async def test_register_user_error_uf():
    user_repository = UserRepositoryMock()
    user_register = UserRegister(user_repository)

    user_data = {
        "user_name":"Maria silva",
        "age":32,
        "uf":"SS"
    }

    with pytest.raises(HttpBadRequestError) as excinfo:
        await user_register.register_user(user_data)

    assert str(excinfo.value) == "Estado invalido"
    assert user_repository.insert_user_att == {}


@pytest.mark.asyncio
async def test_register_user_error_age():
    user_repository = UserRepositoryMock()
    user_register = UserRegister(user_repository)

    user_data = {
        "user_name":"Maria silva",
        "age":130,
        "uf":"SP"
    }

    with pytest.raises(Exception) as excinfo:
        await user_register.register_user(user_data)

    assert str(excinfo.value) == "Idade invalida"
    assert user_repository.insert_user_att == {}