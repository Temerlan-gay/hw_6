class User:
    def __init__(
        self,
        id,
        email,
        full_name,
        password,
        photo
    ):
        self.id = id
        self.email = email
        self.full_name = full_name
        self.password = password
        self.photo = photo


class Flower:
    def __init__(
        self,
        id,
        title,
        count,
        price
    ):
        self.id = id
        self.title = title
        self.count = count
        self.price = price


class Purchase:
    def __init__(
        self,
        user_id,
        flower_id
    ):
        self.user_id = user_id
        self.flower_id = flower_id