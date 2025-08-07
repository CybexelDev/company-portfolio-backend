from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.views import APIView
from rest_framework import status, generics
from django.shortcuts import get_object_or_404
from .models import Customers, Team, Works, Expertise
from .serializers import CustomerSerializer, TeamSerializer, WorkSerializer, ExpertiseSerializer


class WorksListView(APIView):
    def get(self, request):
        categories = request.GET.get("categories")
        if categories:
            category_list = categories.split(",")
            works = Works.objects.filter(category__in=category_list)
        else:
            works = Works.objects.all()
        
        serializer = WorkSerializer(works, many=True, context={"request": request})
        return Response(serializer.data)

class WorkDetailView(APIView):
    def get(self, request, id):
        work = get_object_or_404(Works, id=id)
        serializer = WorkSerializer(work, context={"request": request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class TeamListView(ListAPIView):
    queryset = Team.objects.all()

    def get_serializer_context(self):
        return {'request': self.request}
    
    def get_serializer_class(self):
        return TeamSerializer
    
class CustomersListView(ListAPIView):
    queryset = Customers.objects.all()

    def get_serializer_context(self):
        return {'request': self.request}
    
    def get_serializer_class(self):
        return CustomerSerializer
    
class ExpertiseListView(generics.ListAPIView):
    queryset = Expertise.objects.all()
    serializer_class = ExpertiseSerializer

class ExpertiseDetailView(generics.RetrieveAPIView):
    queryset = Expertise.objects.all()
    serializer_class = ExpertiseSerializer
