from django.urls import path
from AdminApp import views

urlpatterns=[  
     
    path("services/create/", views.create_service, name="create_service"),
    path("services/", views.admin_view_services, name="admin_view_services"),
    path("services/<int:id>/", views.admin_view_single_service, name="admin_view_single_service"),
    path("services/update/<int:id>/", views.update_service, name="update_service"),
    path("services/delete/<int:id>/", views.delete_service, name="delete_service"),

    path("admin_view_messages/", views.admin_view_messages, name="admin_view_messages"),

    # path('view_u_order/', views.view_u_order, name='view_u_order'),
    # path('view_orders/', views.view_orders, name='view_orders'),
    # path('view_user_orders/<int:id>', views.view_user_orders, name='view_user_orders'),
    # path('view_user_order/<int:id>', views.view_user_order, name='view_user_order'),

    ]