from django.shortcuts import render
from django.views import generic
from .models import Recipe, Category

class RecipeList(generic.ListView):
    template_name = 'recipes/index.html'
    context_object_name = 'recipes'
    paginate_by = 6

    def get_queryset(self):
        queryset = Recipe.objects.select_related('category')
        category_slug = self.request.GET.get('category')
        query = self.request.GET.get('q')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if query:
            queryset = queryset.filter(title__icontains=query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context
    
    


class RecipeDetail(generic.DetailView):
    model = Recipe
    template_name = 'recipes/detail.html'
    context_object_name = 'recipe'
    
# Create your views here.
