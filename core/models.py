from django.db import models

# Create your models here.

class Film:
    def __init__(self,id, title, description, dateCreation, country, imageUrl):
        self.id = id
        self.title = title
        self.description = description
        self.dateCreation = dateCreation
        self.country = country
        self.imageUrl = imageUrl


