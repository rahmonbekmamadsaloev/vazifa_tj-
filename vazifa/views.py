from django.shortcuts import render
from rest_framework.views import APIView 
from rest_framework.response import Response 
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from .serializers import ResumeSerializers , VacancySerializers
from .models import *


class ResumeView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        post = Resume.objects.all()
        serializer = ResumeSerializers(post, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = ResumeSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

class PutView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk):
        post = Resume.objects.filter(id=pk).first()
        if post:
            serializer = ResumeSerializers(post)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({'massage': 'Resume not found'}, status=status.HTTP_400_BAD_REQUEST)
    
    def put(self, request, pk):
        post = Resume.objects.filter(id=pk).first()
        if post:
            serializer = ResumeSerializers(post, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PatchView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk):
        post = Resume.objects.filter(id=pk).first()
        if post:
            serializer = ResumeSerializers(post)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({'massage': 'Resume not found'}, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        post = Resume.objects.filter(id=pk).first()
        if post:
            serializer = ResumeSerializers(post, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response({'massage': 'Resume not found'}, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        post = Resume.objects.filter(id=pk).first()
        if post:
            post.delete()
            return Response({'massage': 'Resume delete seccseful'}, status=status.HTTP_200_OK)
        return Response({'eror': 'Resume not found'}, status=status.HTTP_400_BAD_REQUEST)


class VacancyListCreateView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        vacancies = Vacancy.objects.all()
        serializer = VacancySerializers(vacancies, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = VacancySerializers(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VacancyPutView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        vacancy = Vacancy.objects.filter(id=pk).first()
        if vacancy:
            serializer = VacancySerializers(vacancy)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({'message': 'Vacancy not found'}, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        vacancy = Vacancy.objects.filter(id=pk).first()
        if vacancy:
            serializer = VacancySerializers(vacancy, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'message': 'Vacancy not found'}, status=status.HTTP_400_BAD_REQUEST)


class VacancyPatchDeleteView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk):
        vacancy = Vacancy.objects.filter(id=pk).first()
        if vacancy:
            serializer = VacancySerializers(vacancy)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({'message': 'Vacancy not found'}, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        vacancy = Vacancy.objects.filter(id=pk).first()
        if vacancy:
            serializer = VacancySerializers(vacancy, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'message': 'Vacancy not found'}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        vacancy = Vacancy.objects.filter(id=pk).first()
        if vacancy:
            vacancy.delete()
            return Response({'message': 'Vacancy deleted successfully'}, status=status.HTTP_200_OK)
        return Response({'message': 'Vacancy not found'}, status=status.HTTP_400_BAD_REQUEST)
