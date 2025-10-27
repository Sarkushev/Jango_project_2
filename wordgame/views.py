from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Word, TestResult, UserDictionary
import random
import json

def game_view(request):
    words_to_learn = Word.objects.filter(known=False)
    
    if not words_to_learn.exists():
        words_to_learn = Word.objects.all()
    
    if not words_to_learn.exists():
        context = {'error': 'В базе нет слов. Добавьте слова через админку.'}
        return render(request, 'wordgame/game.html', context)
    
    random_word = random.choice(words_to_learn)
    
    # Проверяем, есть ли слово в словаре пользователя
    in_dictionary = False
    if request.user.is_authenticated:
        in_dictionary = UserDictionary.objects.filter(user=request.user, word=random_word).exists()
    
    context = {
        'word': random_word,
        'show_translation': False,
        'in_dictionary': in_dictionary
    }
    return render(request, 'wordgame/game.html', context)

def mark_known(request, word_id):
    word = get_object_or_404(Word, id=word_id)
    word.known = True
    word.save()
    return JsonResponse({'status': 'success'})

def show_translation(request, word_id):
    word = get_object_or_404(Word, id=word_id)
    return JsonResponse({
        'status': 'success',
        'translation': word.translation,
        'pinyin': word.pinyin,
        'example_sentence': word.example_sentence,
        'example_translation': word.example_translation
    })

@login_required
def add_to_dictionary(request, word_id):
    word = get_object_or_404(Word, id=word_id)
    user_dict, created = UserDictionary.objects.get_or_create(
        user=request.user,
        word=word
    )
    
    if created:
        return JsonResponse({'status': 'added', 'message': 'Слово добавлено в ваш словарь'})
    else:
        return JsonResponse({'status': 'exists', 'message': 'Слово уже в вашем словаре'})

@login_required
def remove_from_dictionary(request, word_id):
    word = get_object_or_404(Word, id=word_id)
    deleted, _ = UserDictionary.objects.filter(user=request.user, word=word).delete()
    
    if deleted:
        return JsonResponse({'status': 'removed', 'message': 'Слово удалено из вашего словаря'})
    else:
        return JsonResponse({'status': 'not_found', 'message': 'Слово не найдено в вашем словаре'})

@login_required
def my_dictionary(request):
    user_words = UserDictionary.objects.filter(user=request.user).select_related('word').order_by('-added_at')
    return render(request, 'wordgame/dictionary.html', {'user_words': user_words})

def test_view(request):
    return render(request, 'wordgame/test.html')

def get_test_questions(request):
    all_words = list(Word.objects.all())
    
    if len(all_words) < 4:
        return JsonResponse({'error': 'Недостаточно слов для теста (нужно минимум 4)'})
    
    test_words = random.sample(all_words, min(10, len(all_words)))
    
    questions = []
    for word in test_words:
        other_words = [w for w in all_words if w != word]
        wrong_answers = random.sample(other_words, min(3, len(other_words)))
        
        options = [word.translation] + [w.translation for w in wrong_answers]
        random.shuffle(options)
        
        questions.append({
            'id': word.id,
            'chinese': word.chinese,
            'pinyin': word.pinyin,
            'options': options,
            'correct_answer': word.translation
        })
    
    return JsonResponse({'questions': questions})

def save_test_result(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        score = data.get('score', 0)
        total_questions = data.get('total_questions', 10)
        time_taken = data.get('time_taken', 0)
        
        result = TestResult.objects.create(
            user=request.user if request.user.is_authenticated else None,
            score=score,
            total_questions=total_questions,
            time_taken=time_taken
        )
        
        return JsonResponse({
            'status': 'success',
            'result_id': result.id,
            'score': score,
            'total_questions': total_questions,
            'time_taken': time_taken
        })

def results_view(request):
    if request.user.is_authenticated:
        results = TestResult.objects.filter(user=request.user).order_by('-created_at')[:10]
    else:
        results = TestResult.objects.filter(user__isnull=True).order_by('-created_at')[:10]
    return render(request, 'wordgame/results.html', {'results': results})