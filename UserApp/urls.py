from django.urls import path
from UserApp import views
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    
    path("signup/", views.user_signup, name="user_signup"),
    path("login/", views.user_login, name="user_login"),
    path("change_password/", views.change_password, name="change_password"),

    #*********************PROFILE***********************

    path("view_profile/", views.view_profile, name="view_profile"),
    path("update_profile/", views.update_profile, name="update_profile"),
     path("api/token/refresh/",TokenRefreshView.as_view(), name="token_refresh"),

    #*********************SERVICES***********************

    path("view_services/", views.view_services, name="view_services"),
    # path("view_single_service/<int:id>/", views.view_single_service, name="view_single_service"),

    #***********************SCHEDULE**************************

    path("place_order/",views.place_order,name="place_order"),
    path("view_order/",views.view_order,name="view_order"),

#***********************MESSAGE**************************

    path("contact/", views.contact, name="send_message"),

#************************************PAYMENT**************************************** 

    path("create_payment_intent/",views.create_payment_intent,name="create_payment_intent"),
    path("stripe_webhook/",views.stripe_webhook,name="stripe_webhook"),


#*************************RESET PASSWORD****************************
    # path("address/add/", views.add_address,name="address_add"),
    # path("address/", views.get_addresses,name="get_address"),
    # path("address/default/", views.get_default_address),
    # path("address/update/<int:pk>/", views.update_address),
    # path("address/delete/<int:pk>/", views.delete_address),
    # path("address/default/<int:pk>/", views.set_default_address),



    
]