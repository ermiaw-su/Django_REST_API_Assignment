from django.http import JsonResponse
from .models import Menu
import json
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404

def get_all_menus(request):
    menus = Menu.objects.all()
    data=[]
    for menu in menus:
        data.append({
            "id": str(menu.id),
            "restaurant_name": menu.restaurant_name,
            "menu_name": menu.menu_name,
            "category": menu.category,
            "price": menu.price,
            "spicy_level": menu.spicy_level,
            "is_available": menu.is_available,
            "description": menu.description,
            "created_at": menu.created_at
        })
    return JsonResponse(data, safe=False)

def get_menu_byId(request, id):
    if request.method == "GET":
        menu = Menu.objects.get(id=id)
        return JsonResponse({
            "id": str(menu.id),
            "restaurant_name": menu.restaurant_name,
            "menu_name": menu.menu_name,
            "category": menu.category,
            "price": menu.price,
            "spicy_level": menu.spicy_level,
            "is_available": menu.is_available,
            "description": menu.description,
            "created_at": menu.created_at
        })

@csrf_exempt
def update_menu(request, id):
    if request.method == "PUT":
        try:
            data = json.loads(request.body)
            
            Menu.objects(id=id).update(
                restaurant_name=data["restaurant_name"],
                menu_name=data["menu_name"],
                category=data["category"],
                price=data["price"],
                spicy_level=data["spicy_level"],
                is_available=data["is_available"],
                description=data["description"]
            )
            return JsonResponse({"message": "Menu updated successfully" })
        except:
            return JsonResponse({"message": "Update failed!" })
    
@csrf_exempt
def delete_menu(request, id):
    if request.method == "DELETE":
        try:
            menu = Menu.objects.get(id=id)
            menu.delete()
            return JsonResponse({"message": "Menu deleted successfully" })
        except:
            return JsonResponse({"message": "Delete failed!" })
        
def search_restaurant(request):
    if request.method == "GET":
        # Get the restaurant name from the query parameter
        restaurant_name = request.GET.get("restaurant_name")

        menus = Menu.objects(restaurant_name__icontains=restaurant_name)
        data =[]
        for menu in menus:
            data.append({
                "id": str(menu.id),
                "restaurant_name": menu.restaurant_name,
                "menu_name": menu.menu_name,
                "category": menu.category,
                "price": menu.price,
                "spicy_level": menu.spicy_level,
                "is_available": menu.is_available,
                "description": menu.description,
                "created_at": menu.created_at
            })
        return JsonResponse(data, safe=False)

def filter_category(request, category):
    if request.method == "GET":
        category = request.GET.get("category")
        menus = Menu.objects(category=category)
        data = []
        for menu in menus:
            data.append({
                "id": str(menu.id),
                "restaurant_name": menu.restaurant_name,
                "menu_name": menu.menu_name,
                "category": menu.category,
                "price": menu.price,
                "spicy_level": menu.spicy_level,
                "is_available": menu.is_available,
                "description": menu.description,
                "created_at": menu.created_at
            })
        return JsonResponse(data, safe=False)
    
def filter_availability(request):
    if request.method == "GET":
        is_available = is_available.lower() == "true"
        menus = get_object_or_404(Menu, is_available=is_available)
        data = []
        for menu in menus:
            data.append({
                "id": str(menu.id),
                "restaurant_name": menu.restaurant_name,
                "menu_name": menu.menu_name,
                "category": menu.category,
                "price": menu.price,
                "spicy_level": menu.spicy_level,
                "is_available": menu.is_available,
                "description": menu.description,
                "created_at": menu.created_at
            })
        return JsonResponse(data, safe=False)

@csrf_exempt
def create_menu(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            menu = Menu(
                restaurant_name=data["restaurant_name"],
                menu_name=data["menu_name"],
                category=data["category"],
                price=data["price"],
                spicy_level=data["spicy_level"],
                is_available=data["is_available"],
                description=data["description"]
            )
            menu.save()
            return JsonResponse({"message": "Menu created successfully" })
        except:
            return JsonResponse({"message": "Create failed!" })