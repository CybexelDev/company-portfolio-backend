from django.urls import path
from .views import CustomersListView, TeamListView, WorksListView, ExpertiseListView,ExpertiseDetailView, WorkDetailView

urlpatterns = [
    path("team/",TeamListView.as_view(), name="team"),
    path("works/",WorksListView.as_view(), name="works"),
    path("works/<int:id>/",WorkDetailView.as_view(), name="workdetail"),
    path("customers/",CustomersListView.as_view(), name="customers"),
    path("expertises/",ExpertiseListView.as_view(), name="expertises"),
    path("expertise/<int:pk>/",ExpertiseDetailView.as_view(), name="expertisedetail"),

    path("expertise/", ExpertiseListView.as_view(), name="expertise-list"),
    path("expertise/<int:pk>/", ExpertiseDetailView.as_view(), name="expertise-detail"),
]