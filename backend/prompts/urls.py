from django.urls import path
from .views import prompt_list, create_prompt, prompt_detail

urlpatterns = [
    path('prompts/', prompt_list),
    path('prompts/create/', create_prompt),
    path('prompts/<int:id>/', prompt_detail),
]