from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('cats/<slug:cat_slug>/', views.category_by_slug, name='cats_slug'),
    path('archive/<int:year>', views.archive, name='archive'),
]