from django.db.models import Model
from rest_framework.views import APIView
from rest_framework.response import Response
from django.forms import model_to_dict
from rest_framework.request import Request

from .models import Course, Student

class CourseApiView(APIView):
    def get(self,  request, pk: int=None):
        if not pk:
            courses = Course.objects.all()
            courses_list = []
            for course in courses:
                courses_list.append({
                    'id' : course.pk,
                    'title': course.title,
                    'description': course.description,
                    'price': course.price,
                    'duration': course.duration,
                    'level': course.level,
                    'teacher': course.teacher,
                    'created_at': course.created_at
                })
            return Response(courses_list)
        else:
            course = Course.objects.get(pk=pk)
            return Response(model_to_dict(course))

    def post(self, request: Request, pk: int=None):
        if not pk:
            title = request.data.get('name', None)
            if title:
                course = Course.objects.create(**request.data)
                return Response(model_to_dict(course), status=201)
            return Response({"message": "Xato!!!"}, status=400)
        else:
            return Response({'message': 'Method Post not allowed!'}, status=405)

class StudentApiView(APIView):
    def get(self, request, pk: int=None):
        if not pk:
            students = Student.objects.all()
            students_list = []
            for student in students:
                students_list.append({
                    "id": student.pk,
                    'first_name': student.first_name,
                    'last_name': student.last_name,
                    'birth_date': student.birth_date,
                    'phone': student.phone,
                    'email': student.email,
                    'address': student.address,
                    'joined_date': student.joined_date,
                    'courses': student.course.pk
                })
            return Response(students_list)
        else:
            student = Student.objects.get(pk=pk)
            return Response(model_to_dict(student))

    def post(self, request: Request, pk: int=None):
        if not pk:
            first_name = request.data.get('first_name', None)
            last_name = request.data.get('last_name', None)
            birth_date = request.data.get('birth_date', None)
            phone = request.data.get('phone', None)
            email = request.data.get('email', None)
            address = request.data.get('address', None)
            course = request.data.get('course', None)
            if first_name and last_name and birth_date and birth_date and phone and email and address and course:
                student = Student.objects.create(**request.data)
                return Response(model_to_dict(student), status=201)
            return Response({'message': "Xato!!"}, status=400)
        else:
            return Response({"message": "Post not allowed!"}, status=405)