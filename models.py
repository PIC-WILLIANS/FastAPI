from sqlalchemy import create_engine, Column, Integer, Float, Boolean, String, ForeignKey
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils.types import ChoiceType

# 1 - Cria a conexão do seu Banco
db = create_engine("sqlite:///banco_database/banco.db")

# 2 - cria a base do seu Banco
Base = declarative_base()

# 3 - Criar as classes/tabelas do banco
class User(Base):
    __tablename__ = "users"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    name = Column("name", String)
    email = Column("email", String)
    password = Column("password", String)
    active = Column("active", Boolean)
    admin = Column("admin", Boolean, default=False)
    
    def __init__(self, name, email, password, active=True, admin=False):
        self.name = name
        self.email = email
        self.password = password
        self.active = active
        self.admin = admin

class Order(Base):
    __tablename__ = "orders"
    '''
    STATUS_ORDERS = (
        ("PENDING","PENDING"),
        ("CANCELED", "CANCELED"),
        ("FINISHED", "FINISHED")
    )
    '''

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String)#pending, canceled, finished
    user = Column("user",  ForeignKey("users.id"))
    price = Column("price", Float, nullable="False")

    def __init__(self, user, status="pending", price=0):
        self.user = user
        self.status = status
        self.price = price

class OrderItem(Base):
    __tablename__ = "order_items"

    '''SIZE_ITEMS = (
        ("P", "P"),
        ("M", "M"),
        ("G", "G")
    )
    '''

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    amount = Column("amount", Integer)      #quant
    flavor = Column("flavor", String)   #sabor
    size = Column("size", String)    #P G M
    unit_price = Column("unit_price", Float)   #preço unitario
    order = Column("order", ForeignKey("orders.id"))   #pedido

    def __init__(self, amount, flavor, size, unit_price, order):
        self.amount = amount
        self.flavor = flavor
        self.size = size
        self.unit_price = unit_price
        self.order = order
# 4 - executa a criação dos metadados do seu banco (cria efetivamente o seu banco de dados)
