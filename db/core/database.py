from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


class Base(DeclarativeBase):
    pass


engine = create_engine('sqlite:///database.db', echo=True)
SessionLocal = sessionmaker(bind=engine)


def init_db():
    Base.metadata.create_all(bind=engine)


# def seed_data():
#     from db import User, Category, Expense
#     with SessionLocal() as session:
#         # # 1. Створюємо користувачів
#         # user1 = User(
#         #     telegram_id=123456789,
#         #     username="oleg_kyiv",
#         #     first_name="Олег",
#         # )
#         # user2 = User(
#         #     telegram_id=987654321,
#         #     username="maria_dub",
#         #     first_name="Марія",
#         # )
#         # session.add_all([user1, user2])
#         # session.flush()  # щоб отримати user1.id
#         #
#         # # 2. Створюємо категорії
#         # cat_food = Category(title="Їжа", user_id=user1.id)
#         # cat_transport = Category(title="Транспорт", user_id=user1.id)
#         # cat_entertainment = Category(title="Розваги", user_id=user1.id)
#         # cat_rent = Category(title="Оренда", user_id=user2.id)
#         #
#         # session.add_all([cat_food, cat_transport, cat_entertainment, cat_rent])
#         # session.flush()
#         #
#         # # 3. Створюємо витрати
#         # expenses = [
#         #     Expense(user_id=user1.id, category_id=cat_food.id, amount=45.50, description="Обід у кафе"),
#         #     Expense(user_id=user1.id, category_id=cat_transport.id, amount=120.00, description="Таксі додому"),
#         #     Expense(user_id=user1.id, category_id=cat_entertainment.id, amount=350.00, description="Кіно з друзями"),
#         #     Expense(user_id=user2.id, category_id=cat_rent.id, amount=12000.00, description="Оренда квартири"),
#         #     Expense(user_id=user1.id, category_id=cat_food.id, amount=18.75, description="Кава в Starbucks"),
#         # ]
#         # session.add_all(expenses)
#         #
#         # session.commit()
#         # print("Дані успішно додано!")
#         #
#         # # Показуємо результат
#         # print("\nКористувачі:")
#         # for u in session.query(User).all():
#         #     print(f"  - {u.first_name} (@{u.username}), ID: {u.id}")
#         #
#         # print("\nКатегорії Олега:")
#         # for c in session.query(Category).filter(Category.user_id == user1.id).all():
#         #     print(f"  - {c.title}")
#
#         for u in session.query(Expense).all():
#             print(f"{u.id}, {u.category.title}")


