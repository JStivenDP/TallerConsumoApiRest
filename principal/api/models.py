from django.db import models


class Habilidad(models.Model):
    """Habilidad técnica o de rol.

    Se utiliza para exponer un CRUD RESTful con Django REST Framework.
    """

    id_habilidad = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'habilidad'
        verbose_name = 'Habilidad'
        verbose_name_plural = 'Habilidades'
        ordering = ['id_habilidad']

    def __str__(self):
        return f"{self.nombre} ({self.categoria})" if self.categoria else self.nombre
