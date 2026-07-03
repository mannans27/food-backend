from xmlrpc.client import DateTime
from database import Base
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String, index=True)
    email = Column(String, index=True)
    mobile_no = Column(String, index=True)
    password_hash = Column(String, index=True)
    
    
class Menu(Base):
    __tablename__ = "menu"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    
    
class Items(Base):
    __tablename__ = "item"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    menu_id = Column(Integer,ForeignKey("menu.id"))
    item_name = Column(String, index=True)
    description= Column(String,index=True)
    image_url=Column(String,index=True)
    is_veg=Column(Boolean)
    status=Column(Integer,index=True)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    
    

class Restaurant(Base):
    __tablename__ = "restaurant"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    restaurant_name = Column(String, index=True)
    owner_name = Column(String)
    email = Column(String)
    mobile_no = Column(String)
    address = Column(String)
    city = Column(String)
    state = Column(String)
    pincode = Column(String)
    gst_number = Column(String)
    logo_url = Column(String)
    status = Column(Boolean)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)


    
class Restaurant_menu(Base):
    __tablename__ = "restaurant_menu"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    restaurant_id = Column(Integer,ForeignKey("restaurant.id"))
    description = Column(String)
    price = Column(Integer)
    
    
    is_available = Column(Boolean)
    created_at = Column(DateTime)
    discount = Column(Integer)
    item_id = Column(Integer,ForeignKey("item.id"))
    menu_id = Column(Integer,ForeignKey("menu.id"))
    
class Orders(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(String)
    users = Column(Integer,ForeignKey("users.id"))
    restaurant_id = Column(Integer,ForeignKey("restaurant.id"))
    order_time = Column(DateTime)
    order_status = Column(String)
    created_at = Column(DateTime)
    
    
class Order_item(Base):
    __tablename__ = "order_item"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(Integer,ForeignKey("orders.id"))
    quantity = Column(Integer)
    unit_price = Column(String)
    total_price = Column(String)
    item_id = Column(Integer,ForeignKey("item.id"))
    
    
class Payment(Base):
    __tablename__ = "payment"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    transaction_id = Column(String)
    payment_method = Column(String)
    amount = Column(Integer)
    payment_status = Column(String)
    gateway_response = Column(String)
    paid_at = Column(DateTime )
    created_at = Column(DateTime)
    