from django.urls import path
from . import views

urlpatterns = [
    path('', views.game_view, name='game'),
    path('mark-known/<int:word_id>/', views.mark_known, name='mark_known'),
    path('show-translation/<int:word_id>/', views.show_translation, name='show_translation'),
    path('add-to-dictionary/<int:word_id>/', views.add_to_dictionary, name='add_to_dictionary'),
    path('remove-from-dictionary/<int:word_id>/', views.remove_from_dictionary, name='remove_from_dictionary'),
    path('my-dictionary/', views.my_dictionary, name='my_dictionary'),
    path('test/', views.test_view, name='test'),
    path('test/questions/', views.get_test_questions, name='get_test_questions'),
    path('test/save-result/', views.save_test_result, name='save_test_result'),
    path('results/', views.results_view, name='results'),
]