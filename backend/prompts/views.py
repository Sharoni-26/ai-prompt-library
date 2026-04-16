from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .models import Prompt
import json
import redis

# Redis connection
r = redis.Redis(host='localhost', port=6379, db=0)


# GET all prompts
def prompt_list(request):
    if request.method == "GET":
        prompts = list(Prompt.objects.all().values())
        return JsonResponse(prompts, safe=False)


@csrf_exempt
def create_prompt(request):
    if request.method == "POST":
        data = json.loads(request.body)

        prompt = Prompt.objects.create(
            title=data['title'],
            content=data['content'],
            complexity=data['complexity']
        )

        return JsonResponse({'message': 'Created'})


# GET single prompt + increment views
def prompt_detail(request, id):
    try:
        prompt = Prompt.objects.get(id=id)

        try:
            key = f"prompt:{id}:views"
            view_count = r.incr(key)
        except:
            view_count = 0

        data = {
            'id': prompt.id,
            'title': prompt.title,
            'content': prompt.content,
            'complexity': prompt.complexity,
            'created_at': prompt.created_at,
            'views': view_count
        }

        return JsonResponse(data)

    except Prompt.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)