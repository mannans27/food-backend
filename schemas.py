from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime


# USER SCHEMAS

class UserBase(BaseModel):
    full_name: str
    email: str
    mobile_no: str


class UserCreate(UserBase):
    password_hash: str


class UserUpdate(UserBase):
    pass


class User(UserBase):
    id: int

    class Config:
        from_attributes = True


# MENU SCHEMAS

class MenuBase(BaseModel):
    name: str


class MenuCreate(MenuBase):
    pass


class MenuUpdate(BaseModel):
    name: str


class Menu(MenuBase):
    id: int

    class Config:
        from_attributes = True


# ITEM SCHEMAS

class ItemBase(BaseModel):
    menu_id: int
    item_name: str
    description: Optional[str] = None
    image_url: Optional[str] = None
    is_veg: bool
    status: int
    


class ItemCreate(ItemBase):
    pass


class ItemUpdate(ItemBase):
    pass


class Item(ItemBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


# RESTAURANT SCHEMAS

class RestaurantBase(BaseModel):
    restaurant_name: str
    owner_name: str
    email: str
    mobile_no: str
    address: str
    city: str
    state: str
    pincode: str
    gst_number: str
    logo_url: Optional[str] = None
    status: bool


class RestaurantCreate(RestaurantBase):
    pass


class RestaurantUpdate(RestaurantBase):
    pass


class Restaurant(RestaurantBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


# RESTAURANT MENU SCHEMAS

class RestaurantMenuBase(BaseModel):
    restaurant_id: int
    description: Optional[str] = None
    price: int
    is_available: bool
    discount: Optional[int] = 0
    item_id: int
    menu_id: int


class RestaurantMenuCreate(RestaurantMenuBase):
    pass


class RestaurantMenuUpdate(RestaurantMenuBase):
    pass


class RestaurantMenu(RestaurantMenuBase):
    id: int

    class Config:
        from_attributes = True


# ORDER SCHEMAS

class OrderBase(BaseModel):
    order_id: str
    users: int
    restaurant_id: int
    order_status: str


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    order_status: str


class Orders(OrderBase):
    order_time: Optional[datetime]
    created_at: Optional[datetime]

    class Config:
        from_attributes = True


# ORDER ITEM SCHEMAS

class OrderItemBase(BaseModel):
    order_id: int
    quantity: int
    unit_price: float
    total_price: float
    item_id: int


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemUpdate(OrderItemBase):
    pass


class OrderItem(OrderItemBase):
    id: int

    class Config:
        from_attributes = True



# PAYMENT SCHEMAS


class PaymentBase(BaseModel):
    order_id: int
    transaction_id: str
    payment_method: str
    amount: int
    payment_status: str
    gateway_response: Optional[Any] = None


class PaymentCreate(PaymentBase):
    pass


class PaymentUpdate(BaseModel):
    payment_status: str


class Payment(PaymentBase):
    id: int
    paid_at: Optional[datetime]
    created_at: Optional[datetime]

    class Config:
        from_attributes = True