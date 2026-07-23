from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import permissions, viewsets
from rest_framework.filters import SearchFilter

from .filters import HotelFilter, RoomFilter
from .models import City, Country, Hotel, HotelImage, Room, RoomImage
from .permissions import (
    IsHotelOwnerOrReadOnly,
    IsRoomHotelOwnerOrReadOnly,
)
from .serializers import (
    CityDetailSerializer,
    CountrySerializer,
    HotelCreateSerializer,
    HotelDetailSerializer,
    HotelImageSerializer,
    HotelListSerializer,
    RoomDetailSerializer,
    RoomImageSerializer,
    RoomListSerializer,
)


class CountryViewSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer
    permission_classes = [permissions.AllowAny]


class CityViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = City.objects.all()
    serializer_class = CityDetailSerializer
    permission_classes = [permissions.AllowAny]


class HotelViewSet(viewsets.ModelViewSet):
    queryset = Hotel.objects.all()
    permission_classes = [IsHotelOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['hotel_name']
    filterset_class = HotelFilter

    def get_serializer_class(self):
        if self.action == 'list':
            return HotelListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return HotelCreateSerializer
        return HotelDetailSerializer

    def perform_create(self, serializer):
        serializer.save(owner_id=self.request.user.id)


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    permission_classes = [IsRoomHotelOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_class = RoomFilter

    def get_serializer_class(self):
        if self.action == 'list':
            return RoomListSerializer
        return RoomDetailSerializer


class HotelImageViewSet(viewsets.ModelViewSet):
    queryset = HotelImage.objects.all()
    serializer_class = HotelImageSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class RoomImageViewSet(viewsets.ModelViewSet):
    queryset = RoomImage.objects.all()
    serializer_class = RoomImageSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]