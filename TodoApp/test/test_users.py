from .utils import *
from ..models import Todos, Users
from fastapi import status
from ..routers.users import get_db, get_current_user


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_user(test_user):
    response = client.get('/user')
    response.status_code == status.HTTP_200_OK
    assert response.json()['first_name'] == 'Ben'
    assert response.json()['last_name'] == 'test'
    assert response.json()['email'] == 'Bentest@mail.com'
    assert response.json()['username'] == 'Bentest'
    assert response.json()['phone_number'] == '0488811450'
    assert response.json()['role'] == 'admin'

def test_change_password_success(test_user):
    response = client.put('/user/change_password', json={'password': 'testpassword', 'new_password': 'newpassword'})
    assert response.status_code == status.HTTP_204_NO_CONTENT


def test_change_password_invalid_current_password(test_user):
    response = client.put('/user/change_password', json={'password': 'wrongpassword', 'new_password': 'newpassword'})
    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_change_phone_number(test_user):
    response = client.put('/user/phonenumber/0488833999')
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(Users).filter(Users.id == 1).first()
    assert model.phone_number == '0488833999'