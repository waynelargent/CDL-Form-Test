from django.urls import path
from . import views

app_name="ratings"

urlpatterns = [
    path('', views.ratings_list, name="list"),
    path('pre-trip-inspect/', views.pre_trip_inspect, name="pre-trip-inspect"),
    path('narrative/', views.narrative, name="narrative"),
    path('new-rating/', views.ratings_new, name="new-rating"),
    path('view-my-ratings/', views.view_my_ratings, name="view-my-ratings"),
    # path('<slug:slug>', views.post_page, name="page"),
]