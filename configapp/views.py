from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from rest_framework.decorators import api_view, action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from configapp.models import Cartype, Car, CommitCar
from configapp.serializer import CommitSerializers, CartypeSerializers, \
    CarSerializers
from rest_framework.viewsets import ModelViewSet

class CartypeModelViewSet(ModelViewSet):
    queryset = Cartype.objects.all()
    serializer_class = CartypeSerializers

    @action(detail=True, methods=['POST'])
    def add_car(self, request, *args, **kwargs):
        car_id = request.data['car_id']
        cartype = self.get_object()
        cartype.car.add(car_id)
        cartype.save()
        serializer = CartypeSerializers(cartype)
        return Response(data = serializer.data)

    @action(detail=True, methods=['POST'])
    def remove_car(self, request, pk=None):
        car_id = request.data.get('car_id')
        cartype = self.get_object()
        cartype.car.remove(car_id)
        cartype.save()
        serializer = CartypeSerializers(cartype)
        return Response(data=serializer.data)

    @action(detail=True, methods=['GET'])
    def view_cars(self, request, pk=None):
        cartype = self.get_object()
        cartype.car.all()
        serializer = CartypeSerializers(cartype)
        return Response(data=serializer.data)


class CarModelViewSet(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializers

class CommitApi(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        response = {'success': True}
        commits = CommitCar.objects.filter(author=request.user)
        serializer = CommitSerializers(commits, many=True)
        response['data']=serializer.data
        return Response(data=response)

    @swagger_auto_schema(request_body=CommitSerializers)
    def post(self, request):
        response = {'success': True}
        serializer = CommitSerializers(data=request.data)

        if serializer.is_valid(raise_exception=True):
            serializer.save(author = request.user)
            response['data'] = serializer.data
            return Response(data = response)
        return Response(data = serializer.data)
