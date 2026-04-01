from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from introduction.models import Menu
from .serializers import MenuSerializers

class MenuList(APIView):

    def get(self, request):

        # Take all information from restaurant, category, and available
        restaurant = request.GET.get("restaurant")
        category = request.GET.get("category")
        available = request.GET.get("available")

        # Get all menu
        menus = Menu.objects()

        # Filter menu
        if restaurant:
            menus = menus.filter(restaurant_name__icontains=restaurant)
        if category:
            menus = menus.filter(category=category)
        if available:
            menus = menus.filter(is_available=(available == "true"))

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
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        serializers = MenuSerializers(data=request.data)

        if serializers.is_valid():
            menu = Menu(**serializers.validated_data)
            menu.save()

            return Response({"message": "Menu created successfully"}, status=201)
        
        return Response(serializers.errors, status=400)
    
class MenuDetail(APIView):
    def get_object(self, id):
        try:
            return Menu.objects.get(id=id)
        except:
            return None
        
    def get(self, request, id):
        menu = self.get_object(id)

        if not menu:
            return Response({"message": "Menu not found"}, status=404)
        
        data = {
            "id": str(menu.id),
            "restaurant_name": menu.restaurant_name,
            "menu_name": menu.menu_name,
            "category": menu.category,
            "price": menu.price,
            "spicy_level": menu.spicy_level,
            "is_available": menu.is_available,
            "description": menu.description,
            "created_at": menu.created_at
        }

        return Response(data)
    
    def put(self, request, id):
        menu = self.get_object(id)

        if not menu:
            return Response({"message": "Menu not found"}, status=404)
        
        serializers = MenuSerializers(data=request.data)

        if serializers.is_valid():
            Menu.objects(id=id).update(**serializers.validated_data)
            return Response({"message": "Menu updated successfully"}, status=200)
        
        return Response(serializers.errors, status=400)
    

    def delete(self, request, id):
        menu = self.get_object(id)

        if not menu:
            return Response({"message": "Menu not found"}, status=404)
        
        serializers = MenuSerializers(data=request.data)
        
        if serializers.is_valid():
            Menu.objects(id=id).update(**serializers.validated_data)
            return Response({"message": "Menu updated successfully"}, status=200)