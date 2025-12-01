from rest_framework import serializers
from configapp.models import Cartype, Car, CommitCar


class CarSerializers(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'

class CartypeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cartype
        fields = '__all__'

class CommitSerializers(serializers.ModelSerializer):
    class Meta:
        model = CommitCar
        fields = ['id', 'title', 'author', 'movie']
        read_only_fields = ['author']