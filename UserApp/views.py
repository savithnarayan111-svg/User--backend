import json
from urllib import request
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from rest_framework.authtoken.models import Token
from django.http import HttpResponse, JsonResponse
import stripe
from .models import Order, User
from UserApp.models import  Profile,Service_Booking,Message
from rest_framework.decorators import permission_classes,api_view
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate,login
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.exceptions import ObjectDoesNotExist
from AdminApp.models import Services
from rest_framework.permissions import AllowAny
from rest_framework.decorators import permission_classes
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import AllowAny

@api_view(['POST'])
# @permission_classes([AllowAny])
def user_signup(request):

    data = request.data

    name = data.get("name")
    email = data.get("email")
    phone = data.get("phone")
    password = data.get("password")

    if not email or not phone or not password:
        return Response(
            {"message": "Required fields are missing"},
            status=400
        )

    if User.objects.filter(email=email).exists():
        return Response(
            {"message": "Email already exists"},
            status=400
        )

    user = User.objects.create_user(
        username=email,
        email=email,
        password=password,
        first_name=name
    )
    

    Profile.objects.create(
        user=user,
        phone=phone
    )

    return Response({
        "message": "User created successfully"
    })
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import api_view
from rest_framework.response import Response


from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view

from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import api_view
from django.http import JsonResponse

@api_view(['POST'])
def user_login(request):

    email = request.data.get("email")
    password = request.data.get("password")

    if not email or not password:
        return JsonResponse(
            {"message": "Email and password required"},
            status=400
        )

    # get user by email
    try:
        user_obj = User.objects.get(email=email)
    except User.DoesNotExist:
        return JsonResponse(
            {"message": "Invalid credentials"},
            status=401
        )

    # authenticate using username + password
    user = authenticate(username=user_obj.username, password=password)

    if user is None:
        return JsonResponse(
            {"message": "Invalid credentials"},
            status=401
        )

    refresh = RefreshToken.for_user(user)

    return JsonResponse({
        "access": str(refresh.access_token),
        "refresh": str(refresh),
        "user": {
            "id": user.id,
            "email": user.email,
            "username": user.username
        }
    })


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def change_password(request):
    user = request.user
    current_password = request.data.get("current_password")
    new_password = request.data.get("new_password")
    confirm_password = request.data.get("confirm_password")

    if not current_password or not new_password or not confirm_password:
        return JsonResponse({"error": "All fields are required"},status=400)

    if not user.check_password(current_password):
        return JsonResponse({"error": "Current password is incorrect"},status=400)

    if new_password != confirm_password:
        return JsonResponse({"error": "New password and confirm password do not match"},status=400)

    if len(new_password) < 6:
        return JsonResponse({"error": "New password must be at least 6 characters long"},status=400)

    user.set_password(new_password)
    user.save()

    return JsonResponse({"message": "Password changed successfully"},status=200)


#*****************************PROFILE*******************************


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def view_profile(request):
    user = request.user
    profile = user.profile

    return Response({
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "phone": profile.phone
    })

#UPDATE PROFILE

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    user = request.user
    profile = user.profile 
    user.first_name = request.data.get("first_name", user.first_name)
    user.last_name = request.data.get("last_name", user.last_name)
    user.email = request.data.get("email", user.email)
    user.save()

    profile.phone = request.data.get("phone", profile.phone)
    profile.save()

    return Response({
        "message": "Profile updated successfully",
        "data": {
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
            "phone": profile.phone
        }
    })



#****************************SERVICE****************************

#*VIEW_SERVICES

from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from AdminApp.models import Services


@api_view(['GET'])
@permission_classes([AllowAny])
def view_services(request):
    services = Services.objects.filter(is_available=True).order_by("-id")
    data = []

    for i in services:
        data.append({
            "id": i.id,
            "service_type": i.service_type,
            "description": i.description,
            "ideal_for": i.ideal_for,
            "features":i.features,
            "price": str(i.price),
            "photo": i.photo.url if i.photo else None,
            "estimated_time": i.estimated_time,
            "is_available": i.is_available,
            "created_at": i.created_at,
            "updated_at": i.updated_at
        })

    return JsonResponse(data, safe=False)


# @api_view(['GET'])
# @permission_classes([AllowAny])
# def view_single_service(request, id):
#     try:
#         service = Services.objects.get(id=id, is_available=True)
#     except Services.DoesNotExist:
#         return JsonResponse({"error": "Service not found"}, status=404)

#     data = {
#         "id": service.id,
#         "service_type": service.service_type,
#         "description": service.description,
#         "price": str(service.price),
#         "estimated_time": service.estimated_time,
#         "is_available": service.is_available,
#         "created_at": service.created_at,
#         "updated_at": service.updated_at
#     }

#     return JsonResponse(data)

#*************************SCHEDEULE*****************************

#SERVICE_BOOKING


@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def place_order(request):

    rfull_name = request.data.get("name")
    rphone = request.data.get("phone")
    rmail = request.data.get("email")
    raddress = request.data.get("address")  
    rcity = request.data.get("city")
    rzipcode = request.data.get("zipcode")
    rservice_type = request.data.get("service")
    rsize = request.data.get("size")
    rdate = request.data.get("date")
    rtime = request.data.get("time")

    Service_Booking.objects.create(
        # user=request.user,
        user=None,
        full_name=rfull_name,
        phone=rphone,
        email=rmail,
        street_address=raddress,
        city=rcity,
        zipcode=rzipcode,
        service=rservice_type,
        size=rsize,          # added here
        date=rdate,
        time=rtime,
        Delivery_mode="Normal"
    )

    return JsonResponse({"message": "Success"})

    
#VIEW_ORDER

@api_view(['GET'])
def view_order(request):
        schedule=Service_Booking.objects.filter(user=request.user)
        data=[]
        for i in schedule:
            data.append(
                {
                    "full_name":i.full_name,
                    "phone":i.phone,
                    "email":i.email,
                    "street_address":i.street_address,
                    "city":i.city,
                    "zipcode":i.zipcode,
                    "service":i.service,
                    "date":i.date,
                    "time":i.time
                }
            )
        return JsonResponse(data,safe=False)

#******************MESSAGE***************

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.http import HttpResponse

@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def contact(request):

    rname=request.data.get("name")
    rmail = request.data.get("email")
    rsubject = request.data.get("subject")
    rmessage = request.data.get("message")

    if not rmail:
        return HttpResponse("This is mandatory")

    Message.objects.create(
        # user=request.user,
        name=rname,
        email=rmail,
        subject=rsubject,
        message=rmessage
    )

    return HttpResponse("Success")


# .....................PAYMENT.........................


# views.py
import stripe
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Order

stripe.api_key = settings.STRIPE_SECRET_KEY
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_payment_intent(request):

    try:

        amount = int(request.data.get("amount", 0))

        amount = amount * 100

        print("Amount:", amount)

        intent = stripe.PaymentIntent.create(
            amount=amount,
            currency="inr",
        )

        print("Intent:", intent)

        order = Order.objects.create(
            user=request.user,
            amount=amount,
            stripe_payment_intent=intent.id,
            status="PENDING"
        )

        return Response({
            "client_secret": intent.client_secret
        })

    except Exception as e:

        print("STRIPE ERROR:", str(e))

        return Response({
            "error": str(e)
        }, status=500)

import stripe
import json
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt


import stripe
from django.conf import settings
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get("HTTP_STRIPE_SIGNATURE")

    try:
        event = stripe.Webhook.construct_event(
            payload,
            sig_header,
            settings.STRIPE_WEBHOOK_SECRET
        )

        print(event["type"])

    except Exception as e:
        print(e)
        return HttpResponse(status=400)

    return HttpResponse(status=200)


