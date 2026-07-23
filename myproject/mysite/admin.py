from django.contrib import admin
from .models import (Country, City, Hotel, HotelImage, Room, RoomImage)

class RoomImageInline(admin.TabularInline):
    model = RoomImage
    extra = 1

class HotelImageInline(admin.TabularInline):
    model = HotelImage
    extra = 1

admin.site.register(Country)
admin.site.register(City)
admin.site.register(Hotel)
admin.site.register(Room)
