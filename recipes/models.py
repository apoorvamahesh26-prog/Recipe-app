from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=80, unique=True)

    class Meta:
        verbose_name_plural = 'categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Recipe(models.Model):
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, related_name='recipes')
    photo = models.ImageField(upload_to='recipes/', blank=True, null=True)
    servings = models.PositiveIntegerField(default=4)
    prep_time_minutes = models.PositiveIntegerField(default=15)
    ingredients = models.TextField(
        help_text='One ingredient per line, e.g. "2 cups flour"')
    instructions = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_on']

    def __str__(self):
        return self.title