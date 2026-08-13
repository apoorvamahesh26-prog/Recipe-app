from django.urls import path
from . import views

urlpatterns = [
    path('', views.RecipeList.as_view(), name='recipe_list'),
    path('recipe/<slug:slug>/', views.RecipeDetail.as_view(), name='recipe_detail'),
]