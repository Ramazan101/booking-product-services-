from django.urls import include, path
from rest_framework.routers import SimpleRouter
from .views import (
    CityViewSet, CountryViewSet, HotelImageViewSet,
    HotelViewSet, RoomImageViewSet, RoomViewSet
)

router = SimpleRouter()
router.register(r'country', CountryViewSet, basename='country')
router.register(r'city', CityViewSet, basename='city')
router.register(r'hotel', HotelViewSet, basename='hotel')
router.register(r'room', RoomViewSet, basename='room')
router.register(r'hotel_image', HotelImageViewSet, basename='hotel_image')
router.register(r'room_image', RoomImageViewSet, basename='room_image')

urlpatterns = [
    path('', include(router.urls)),
]