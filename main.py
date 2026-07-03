from fastapi import FastAPI, Depends, HTTPException
import services, models, schemas
from database import get_db, engine, create_table
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:5173",    # React default port
   
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],        # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],        # Allows all headers
)
models.Base.metadata.create_all(bind=engine)
# =========================
# USER APIs
# =========================

@app.post('/users/', response_model=schemas.User, status_code=201)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return services.create_user(db, user)


@app.get('/users/', response_model=list[schemas.User])
def get_users(db: Session = Depends(get_db)):
    return services.get_users(db)


@app.get('/users/{user_id}', response_model=schemas.User)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = services.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.put('/users/{user_id}', response_model=schemas.User)
def update_user(user_id: int, user: schemas.UserUpdate, db: Session = Depends(get_db)):
    updated = services.update_user(db, user_id, user)
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated


@app.delete('/users/{user_id}', status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    deleted = services.delete_user(db, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")


# =========================
# MENU APIs
# =========================

@app.post('/menu/', response_model=schemas.Menu, status_code=201)
def create_menu(menu: schemas.MenuCreate, db: Session = Depends(get_db)):
    return services.create_menu(db, menu)


@app.get('/menu/', response_model=list[schemas.Menu])
def get_menus(db: Session = Depends(get_db)):
    return services.get_menus(db)


@app.get('/menu/{menu_id}', response_model=schemas.Menu)
def get_menu(menu_id: int, db: Session = Depends(get_db)):
    menu = services.get_menu(db, menu_id)
    if not menu:
        raise HTTPException(status_code=404, detail="Menu not found")
    return menu


@app.put('/menu/{menu_id}', response_model=schemas.Menu)
def update_menu(menu_id: int, menu: schemas.MenuUpdate, db: Session = Depends(get_db)):
    updated = services.update_menu(db, menu_id, menu)
    if not updated:
        raise HTTPException(status_code=404, detail="Menu not found")
    return updated


@app.delete('/menu/{menu_id}', status_code=204)
def delete_menu(menu_id: int, db: Session = Depends(get_db)):
    deleted = services.delete_menu(db, menu_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Menu not found")


# =========================
# ITEM APIs
# =========================

@app.post('/item/', response_model=schemas.Item, status_code=201)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    return services.create_item(db, item)


@app.get('/items/', response_model=list[schemas.Item])
def get_item(db: Session = Depends(get_db)):
    return services.get_items(db)


@app.get('/item/{item_id}', response_model=schemas.Item)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = services.get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.put('/item/{item_id}', response_model=schemas.Item)
def update_item(item_id: int, item: schemas.ItemUpdate, db: Session = Depends(get_db)):
    updated = services.update_item(db, item_id, item)
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated


@app.delete('/item/{item_id}', status_code=204)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    deleted = services.delete_item(db, item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")


# =========================
# RESTAURANT APIs
# =========================

@app.post('/restaurant/', response_model=schemas.Restaurant, status_code=201)
def create_restaurant(data: schemas.RestaurantCreate, db: Session = Depends(get_db)):
    return services.create_restaurant(db, data)


@app.get('/restaurant/', response_model=list[schemas.Restaurant])
def get_restaurant(db: Session = Depends(get_db)):
    return services.get_restaurants(db)


@app.get('/restaurant/{restaurant_id}', response_model=schemas.Restaurant)
def get_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    restaurant = services.get_restaurant(db, restaurant_id)
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return restaurant


@app.put('/restaurant/{restaurant_id}', response_model=schemas.Restaurant)
def update_restaurant(restaurant_id: int, data: schemas.RestaurantUpdate, db: Session = Depends(get_db)):
    updated = services.update_restaurant(db, restaurant_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return updated


@app.delete('/restaurant/{restaurant_id}', status_code=204)
def delete_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    deleted = services.delete_restaurant(db, restaurant_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Restaurant not found")


# =========================
# RESTAURANT MENU APIs
# =========================

@app.post('/restaurant-menu/', response_model=schemas.RestaurantMenu, status_code=201)
def create_restaurant_menu(data: schemas.RestaurantMenuCreate, db: Session = Depends(get_db)):
    return services.create_restaurant_menu(db, data)


@app.get('/restaurant-menu/', response_model=list[schemas.RestaurantMenu])
def get_restaurant_menus(db: Session = Depends(get_db)):
    return services.get_restaurant_menus(db)




@app.put('/restaurant-menu/{id}', response_model=schemas.RestaurantMenu)
def update_restaurant_menu(id: int, data: schemas.RestaurantMenuUpdate, db: Session = Depends(get_db)):
    updated = services.update_restaurant_menu(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Restaurant menu not found")
    return updated


@app.delete('/restaurant-menu/{id}', status_code=204)
def delete_restaurant_menu(id: int, db: Session = Depends(get_db)):
    deleted = services.delete_restaurant_menu(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Restaurant menu not found")


# =========================
# ORDER APIs
# =========================

@app.post('/orders/', response_model=schemas.Orders, status_code=201)
def create_order(data: schemas.OrderCreate, db: Session = Depends(get_db)):
    return services.create_order(db, data)


@app.get('/orders/', response_model=list[schemas.Orders])
def get_orders(db: Session = Depends(get_db)):
    return services.get_orders(db)


@app.get('/orders/{order_id}', response_model=schemas.Orders)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = services.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.put('/orders/{order_id}', response_model=schemas.Orders)
def update_order(order_id: int, data: schemas.OrderUpdate, db: Session = Depends(get_db)):
    updated = services.update_order(db, order_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Order not found")
    return updated


@app.delete('/orders/{order_id}', status_code=204)
def delete_order(order_id: int, db: Session = Depends(get_db)):
    deleted = services.delete_order(db, order_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Order not found")


# =========================
# ORDER ITEM APIs
# =========================

@app.post('/order-items/', response_model=schemas.OrderItem, status_code=201)
def create_order_item(data: schemas.OrderItemCreate, db: Session = Depends(get_db)):
    return services.create_order_item(db, data)


@app.get('/order-items/', response_model=list[schemas.OrderItem])
def get_order_items(db: Session = Depends(get_db)):
    return services.get_order_items(db)


@app.get('/order-item/{id}', response_model=schemas.OrderItem)
def get_order_item(id: int, db: Session = Depends(get_db)):
    order_item = services.get_order_item(db, id)
    if not order_item:
        raise HTTPException(status_code=404, detail="Order item not found")
    return order_item


@app.put('/order-item/{id}', response_model=schemas.OrderItem)
def update_order_item(id: int, data: schemas.OrderItemUpdate, db: Session = Depends(get_db)):
    updated = services.update_order_item(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Order item not found")
    return updated


@app.delete('/order-item/{id}', status_code=204)
def delete_order_item(id: int, db: Session = Depends(get_db)):
    deleted = services.delete_order_item(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Order item not found")


# =========================
# PAYMENT APIs
# =========================

@app.post('/payments/', response_model=schemas.Payment, status_code=201)
def create_payment(data: schemas.PaymentCreate, db: Session = Depends(get_db)):
    return services.create_payment(db, data)


@app.get('/payments/', response_model=list[schemas.Payment])
def get_payments(db: Session = Depends(get_db)):
    return services.get_payments(db)


@app.get('/payments/{payment_id}', response_model=schemas.Payment)
def get_payment(payment_id: int, db: Session = Depends(get_db)):
    payment = services.get_payment(db, payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment


@app.put('/payments/{payment_id}', response_model=schemas.Payment)
def update_payment(payment_id: int, data: schemas.PaymentUpdate, db: Session = Depends(get_db)):
    updated = services.update_payment(db, payment_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Payment not found")
    return updated


@app.delete('/payments/{payment_id}', status_code=204)
def delete_payment(payment_id: int, db: Session = Depends(get_db)):
    deleted = services.delete_payment(db, payment_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Payment not found")