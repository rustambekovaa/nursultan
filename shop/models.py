from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=200,verbose_name="Называние")

    def __str__(self):
        return self.name



class Clothes(models.Model):
    title = models.CharField(max_length=200, verbose_name="Называние", null=True)
    category = models.ForeignKey(Category,on_delete=models.PROTECT, related_name="clothes")
    image = models.ImageField(verbose_name="Изображение", null = True)
    description = models.TextField( verbose_name="Описание" )
    price = models.DecimalField(max_digits=8,decimal_places=2, verbose_name="Цена")
    size = models.IntegerField(verbose_name="Размер")
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    color = models.CharField(blank=True)
    year = models.IntegerField()

    class Meta:
        verbose_name = "Одежда"
        verbose_name_plural = "Одежды"


    def __str__(self):
        return self.title




