from models import User, Flower, Purchase


class UsersRepository:
    def __init__(self):
        self.users = []
        self.current_id = 1

    def add_user(
        self,
        email,
        full_name,
        password,
        photo
    ):
        user = User(
            id=self.current_id,
            email=email,
            full_name=full_name,
            password=password,
            photo=photo
        )

        self.users.append(user)
        self.current_id += 1

        return user

    def get_by_email(self, email):
        for user in self.users:
            if user.email == email:
                return user

    def get_by_id(self, id):
        for user in self.users:
            if user.id == id:
                return user


class FlowersRepository:
    def __init__(self):
        self.flowers = []
        self.current_id = 1

    def add_flower(
        self,
        title,
        count,
        price
    ):
        flower = Flower(
            id=self.current_id,
            title=title,
            count=count,
            price=price
        )

        self.flowers.append(flower)
        self.current_id += 1

    def get_all(self):
        return self.flowers

    def get_by_id(self, id):
        for flower in self.flowers:
            if flower.id == id:
                return flower


class PurchasesRepository:
    def __init__(self):
        self.purchases = []

    def add_purchase(
        self,
        user_id,
        flower_id
    ):
        purchase = Purchase(
            user_id=user_id,
            flower_id=flower_id
        )

        self.purchases.append(purchase)

    def get_by_user_id(self, user_id):
        result = []

        for purchase in self.purchases:
            if purchase.user_id == user_id:
                result.append(purchase)

        return result