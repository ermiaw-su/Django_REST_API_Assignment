from mongoengine import Document, StringField, DateField, IntField, BooleanField, FloatField
import datetime

class Menu(Document):
    restaurant_name= StringField(required=True, max_length=100)
    menu_name= StringField(required=True, max_length=100)
    category= StringField(required=True, choices=["Food", "Drink"])
    price= FloatField(required=True)
    spicy_level= IntField(required=True, choices=[1,2,3,4,5])
    is_available= BooleanField(required=True)
    description= StringField(required=True, max_length=1000)
    created_at= DateField(required=True, default=datetime.datetime.now())