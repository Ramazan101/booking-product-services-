from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Country(models.Model):
    country_name = models.CharField(max_length=100, unique=True)
    country_img = models.ImageField(upload_to='images/', null=True, blank=True)

    def __str__(self):
        return self.country_name


class City(models.Model):
    city_name = models.CharField(max_length=32)
    city_img = models.ImageField(upload_to='images/', null=True, blank=True)

    def __str__(self):
        return self.city_name


class Hotel(models.Model):
    owner_id = models.IntegerField()
    hotel_name = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='hotel_city')
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    hotel_stars = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    street = models.CharField(max_length=100)
    postal_index = models.PositiveIntegerField()
    description = models.TextField()

    def __str__(self):
        return self.hotel_name


class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_image')
    hotel_image = models.ImageField(upload_to='images/')

    def __str__(self):
        return f'{self.hotel}, {self.hotel_image}'


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_room')
    room_number = models.IntegerField()
    room_description = models.TextField()
    price = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f'{self.hotel}, {self.room_number}'


class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='room_images')
    room_image = models.ImageField(upload_to='images/')

    def __str__(self):
        return f'{self.room}, {self.room_image}'