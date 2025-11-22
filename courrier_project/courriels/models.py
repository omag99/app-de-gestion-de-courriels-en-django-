from django.db import models
from django.contrib.auth.models import User

class CourrierEntrant(models.Model):
    expediteur = models.CharField(max_length=255)
    objet = models.CharField(max_length=500)
    contenu = models.TextField(blank=True)
    date_reception = models.DateTimeField(auto_now_add=True)
    fichier = models.FileField(upload_to="courriers/entrants/", blank=True, null=True)

    def __str__(self):
        return f"{self.objet} - {self.expediteur}"


class CourrierSortant(models.Model):
    destinataire = models.CharField(max_length=255)
    objet = models.CharField(max_length=500)
    contenu = models.TextField()
    auteur = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    date_envoi = models.DateTimeField(auto_now_add=True)
    fichier = models.FileField(upload_to="courriers/sortants/", blank=True, null=True)

    def __str__(self):
        return f"{self.objet} - {self.destinataire}"
