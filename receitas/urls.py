from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('receita/<int:receita_id>/', views.detalhe, name='detalhe'),
    path('receita/<int:receita_id>/fiz/', views.fiz_receita, name='fiz'),
    path('nova/', views.cadastrar, name='cadastrar'),
]
