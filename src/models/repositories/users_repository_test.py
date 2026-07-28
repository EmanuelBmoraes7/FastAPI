import pytest
from .users_repository import UsersRepository


@pytest.mark.asyncio
@pytest.mark.skip(reason="insert in db.")
async def test_insert_user():
    new_user = {
        "user_name": "Nome de teste",
        "age": 30,
        "uf": "SP",
    }

    repo = UsersRepository()
    await repo.insert_user(new_user)

@pytest.mark.skip(reason="select in db.")
@pytest.mark.asyncio
async def test_get_user_by_name():
    repo = UsersRepository()
    response = await repo.get_user_by_name("Nome de teste")
    print()
    print(response)