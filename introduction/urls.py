from django.urls import path
from . import views

urlpatterns = [
    path('/menus', views.get_all_menus),
    path('/menus/<str:id>', views.get_menu_byId),
    path('/menus/create', views.create_menu),
    path('/menus/update/<str:id>', views.update_menu),
    path('/menus/delete/<str:id>', views.delete_menu),
    path('/menus')
]