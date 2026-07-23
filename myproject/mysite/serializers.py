from rest_framework import serializers
from .models import City, Country, Hotel, HotelImage, Room, RoomImage


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name', 'country_img']


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = '__all__'


class CitySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class HotelListSerializer(serializers.ModelSerializer):
    city = CitySimpleSerializer()
    country = CountrySerializer()

    class Meta:
        model = Hotel
        fields = '__all__'


class CityDetailSerializer(serializers.ModelSerializer):
    hotel_city = HotelListSerializer(many=True, read_only=True)

    class Meta:
        model = City
        fields = ['city_name', 'city_img', 'hotel_city']


class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = '__all__'


class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = '__all__'


class RoomListSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = ['id', 'hotel', 'room_images', 'room_number', 'price']


class RoomDetailSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = ['id', 'hotel', 'room_images', 'room_number', 'price', 'room_description']


class HotelDetailSerializer(serializers.ModelSerializer):
    hotel_image = HotelImageSerializer(many=True, read_only=True)
    hotel_room = RoomListSerializer(many=True, read_only=True)

    class Meta:
        model = Hotel
        fields = [
            'id', 'owner_id', 'hotel_image', 'hotel_name', 'city',
            'country', 'hotel_stars', 'street', 'postal_index',
            'description', 'hotel_room'
        ]


class HotelCreateSerializer(serializers.ModelSerializer):
    owner_id = serializers.IntegerField(read_only=True)
    class Meta:
        model = Hotel
        fields = [
            "id", "owner_id", "hotel_name", "country", "city",
            "hotel_stars", "street", "postal_index", "description"
        ]