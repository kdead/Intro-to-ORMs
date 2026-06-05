from sqlalchemy import (create_engine, Column, Integer, String, ForeignKey, Boolean, func)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    orders = relationship('Order', back_populates='user')

class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)

    orders = relationship('Order', back_populates='product')

class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    status = Column(Boolean, default=False)

    user = relationship('User', back_populates='orders')
    product =relationship('Product', back_populates='orders')

Base.metadata.create_all(engine)

 # Part 4: Insert Data
 # Users
user1 = User(name="Michelle Williams", email="michellewilliams@email.com")
user2 = User(name="Kelly Rowland", email="kellyrowland1@email.com")
user3 = User(name="Micheal Jordan", email="michaeal.b.jordan@email.com")  

#Products
product1 = Product(name="airpods", price=125)
product2 = Product(name="laptop", price=550)
product3 = Product(name="monitor", price=200)

# add users & products to the session
session.add_all([user1, user2, user3])
session.add_all([product1, product2, product3])
session.commit()

# orders
order1 = Order(user_id=user1.id, product_id=product1.id, quantity=1)
order2 = Order(user_id=user2.id, product_id=product2.id, quantity=1)
order3 = Order(user_id=user2.id, product_id=product3.id, quantity=2)
order4 = Order(user_id=user3.id, product_id=product1.id, quantity=2)

# add orders to session
session.add_all([order1, order2, order3, order4])
session.commit()

# Part 5: Queries
all_users = session.query(User).all()
for user in all_users:
    print(user.id, user.name, user.email)

all_products = session.query(Product).all()
for product in all_products:
    print(product.name, product.price)

all_orders = session.query(Order).all()
for order in all_orders:
    print(order.user.name, order.product.name, order.quantity)

product_update = session.query(Product).filter_by(id=1).first()
product_update.price = 199
session.commit()

# Delete a user
session.query(Order).filter_by(user_id=3).delete()
delete_user = session.query(User).filter_by(id=3).first()
session.delete(delete_user)
session.commit()

# Part 6 : Bonus
unshipped = session.query(Order).filter(Order.status == False).all()
for order in unshipped:
    print(order.user.name, order.product.name, order.quantity)

order_counts = (
    session.query(User.name, func.count(Order.id).label('total_orders'))
    .join(Order, User.id == Order.user_id)
    .group_by(User.id)
    .all()
)    

for row in order_counts:
    print(row.name, row.total_orders)