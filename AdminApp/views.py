from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

from UserApp.models import Message
from .models import Services


def is_admin(user):
    return user.is_staff or user.is_superuser


@api_view(["POST"])
def create_service(request):

    service_type = request.data.get("service_type")
    description = request.data.get("description")
    price = request.data.get("price")
    ideal_for = request.data.get("ideal_for")
    estimated_time = request.data.get("estimated_time")
    is_available = request.data.get("is_available", True)
    photo = request.FILES.get("photo")   
    features = request.data.get("features")
    features = request.data.get("features")
    if features:
        features = [item.strip() for item in features.split(",")]
    Services.features = features

    if not service_type or not description or not price or not estimated_time:
        return JsonResponse({"error": "All fields are required"}, status=400)

    service = Services.objects.create(
        service_type=service_type,
        description=description,
        ideal_for=ideal_for,
        photo=photo,
        price=price,
        features=features,
        estimated_time=estimated_time,
        is_available=is_available,
    )

    return JsonResponse({
        "message": "Service created successfully",
        "data": {
            "id": service.id,
            "service_type": service.service_type,
            "description": service.description,
            "photo": service.photo.url if service.photo else None,
            "features": service.features,
            "ideal_for": service.ideal_for,
            "price": str(service.price),
            "estimated_time": service.estimated_time,
            "is_available": service.is_available,
            "created_at": service.created_at,
            "updated_at": service.updated_at,
        }
    }, status=201)

@api_view(["GET"])
def admin_view_services(request):
    services = Services.objects.all().order_by("-id")

    data = []

    for service in services:
        data.append({
            "id": service.id,
            "service_type": service.service_type,
            "description": service.description,
            "price": str(service.price),
            "estimated_time": service.estimated_time,
            "is_available": service.is_available,
            "ideal_for":service.ideal_for,
            "photo": service.photo.url if service.photo else None,
            "created_at": service.created_at,
            "updated_at": service.updated_at,
        })

    return JsonResponse(data, safe=False)

@api_view(["GET"])
def admin_view_single_service(request, id):
    try:
        service = Services.objects.get(id=id)
    except Services.DoesNotExist:
        return JsonResponse({"error": "Service not found"}, status=404)

    data = {
        "id": service.id,
        "service_type": service.service_type,
        "description": service.description,
        "price": str(service.price),
        "estimated_time": service.estimated_time,
        "is_available": service.is_available,
        "photo": service.photo.url if service.photo else None,
        "created_at": service.created_at,
        "updated_at": service.updated_at,
    }

    return JsonResponse(data)


@api_view(["PUT", "PATCH"])
# @permission_classes([IsAuthenticated])
def update_service(request, id):
    # if not is_admin(request.user):
        # return JsonResponse({"error": "Permission denied"}, status=403)

    try:
        service = Services.objects.get(id=id)
    except Services.DoesNotExist:
        return JsonResponse({"error": "Service not found"}, status=404)

    service.service_type = request.data.get(
        "service_type", service.service_type
    )

    service.description = request.data.get(
        "description", service.description
    )

    service.price = request.data.get(
        "price", service.price
    )

    service.estimated_time = request.data.get(
        "estimated_time", service.estimated_time
    )

    if "is_available" in request.data:
        value = request.data.get("is_available")
        service.is_available = str(value).lower() in ["true", "1", "yes"]

    # Update photo if uploaded
    if request.FILES.get("photo"):
        service.photo = request.FILES["photo"]

    service.save()

    return JsonResponse({
        "message": "Service updated successfully",
        "data": {
            "id": service.id,
            "service_type": service.service_type,
            "description": service.description,
            "price": str(service.price),
            "estimated_time": service.estimated_time,
            "is_available": service.is_available,
            "photo": service.photo.url if service.photo else None,
            "created_at": service.created_at,
            "updated_at": service.updated_at,
        }
    })


@api_view(["DELETE"])
# @permission_classes([IsAuthenticated])
def delete_service(request, id):
    # if not is_admin(request.user):
        # return JsonResponse({"error": "Permission denied"}, status=403)

    try:
        service = Services.objects.get(id=id)
    except Services.DoesNotExist:
        return JsonResponse({"error": "Service not found"}, status=404)

    service.delete()

    return JsonResponse({
        "message": "Service deleted successfully"
    })




@api_view(["GET"])
def admin_view_messages(request):
    messages = Message.objects.all().order_by("-id")
    data = []
    for msg in messages:
        data.append({
            "id": msg.id,
            "name": msg.name,
            "email": msg.email,
            "subject": msg.subject,
            "message": msg.message,
        })

    return JsonResponse(data, safe=False)