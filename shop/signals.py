from django.db.models.signals  import post_save

from .models import Clothes

from django.dispatch import receiver

@receiver(post_save, sender = Clothes)
def crear_cloth_signal(sender, instance,created, **kwargs ):
    if created:
        print(f' товар {instance.title} добавлен!!!!')