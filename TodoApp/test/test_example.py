import pytest

def test_equal_or_not_equal():
    assert 3 == 3
    assert 1 != 3


def test_is_instance():
    assert isinstance("This is a string", str)
    assert not isinstance(5, str)

def test_type():
    assert type(True == bool)
    assert type('This is a string' == str)


def test_boolean():
    validates = True
    assert validates is True
    assert ('hello' == 'world') is False


def test_bigger_or_less_than():
    assert 7 > 3
    assert 4 < 10

def test_lists():
    num_list = [1, 2, 3, 4, 5]
    any_list = [False, False]
    assert 1 in num_list
    assert 6 not in num_list
    assert all(num_list)
    assert not any(any_list)

class Student():
    def __init__(self, first_name: str, last_name: str, major: str, years: int):
        self.first_name = first_name
        self.last_name = last_name
        self.major = major
        self.years = years

@pytest.fixture
def default_employee():
    return Student('John', 'Doe', 'Computer Science', 3)

def test_student_initialization(default_employee):
    assert default_employee.first_name == 'John', 'First name should be John'
    assert default_employee.last_name == 'Doe', 'Last name should be Doe'
    assert default_employee.major == 'Computer Science'
    assert default_employee.years == 3