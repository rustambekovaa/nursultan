from django.contrib import admin

from .models import Clothes , Category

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
    # list_filter = ('created_at',)
    # list_editable = ('price',)
    # # readonly_fields = ('size',)
    # list_per_page = 1
    # exclude = ('price',)
    date_hierarchy = 'created_at'
    # save_on_top  = True

    # fieldsets = (
    #     ('General',{
    #         "fields":('title','description','color',)
    #     }),
    #      ('Price',{
    #         "fields":('size','price','year',)
    #     }),
    #      ('Status',{
    #         "fields":('is_active',)
    #     }),

    # )

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ( 'id','name',)