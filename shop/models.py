from django.db import models
from django.utils.safestring import mark_safe



class Category(models.Model):
    name = models.CharField(max_length=200,verbose_name="Называние")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Color(models.Model):
    name = models.CharField(max_length=200, null=True, blank=True)

    class Meta:
        verbose_name = "Цвет"
        verbose_name_plural = "Цвет"

    def __str__(self):
        return self.name



class Clothes(models.Model):
    title = models.CharField(max_length=200, verbose_name="Называние",blank=True, null=True)
    category = models.ForeignKey(Category,on_delete=models.PROTECT,blank=True,null=True, related_name="clothes")
    tag = models.ManyToManyField(Color)
    image = models.ImageField(verbose_name="Изображение",blank=True, null = True)
    description = models.TextField(blank=True,verbose_name="Описание",null = True)
    price = models.DecimalField(blank=True,max_digits=8,null=True,decimal_places=2, verbose_name="Цена")
    size = models.IntegerField(blank=True,null=True,verbose_name="Размер")
    created_at = models.DateTimeField(blank=True,null=True,auto_now_add=True)
    update_at = models.DateTimeField(blank=True,null=True,auto_now=True)
    is_active = models.BooleanField(default=True)
    color = models.CharField(null=True,blank=True)
    year = models.IntegerField(null=True,blank=True)


    def foto(self):
        if self.image:
            return mark_safe(f'<img src="{self.image.url}" alt="" width="70" height="70">')
        return "нет фото"
    foto.short_description = "Фото"
    
    class Meta:
        ordering = ('-created_at',)
        verbose_name = "Одежда"
        verbose_name_plural = "Одежды"


    def __str__(self):
         return self.title




