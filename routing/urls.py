from django.urls import path
from .views import RoutePlanView, route_map_view
urlpatterns=[
    path("route/",RoutePlanView.as_view(),name="route-plan"),
    path("route/map/",route_map_view,name="route-map"),
    ]