from django.contrib import admin

from .models import Clothes , Category, Color

@admin.register(Clothes)
class ClothesAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'price',
        'size',
        'created_at',
        'update_at',
        'is_active',
        'foto',
    )
    search_fields = ('id', 'title',)
    list_display_links =  ('id', 'title',)
 
    date_hierarchy = 'created_at'
   

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ( 'id','name',)


@admin.register(Color)
class ColorAdmin(admin.ModelAdmin):
    list_display = ( 'id','name',)