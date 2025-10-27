from django.db import models
from django.contrib.auth.models import User

class Word(models.Model):
    chinese = models.CharField(max_length=50, verbose_name="Китайские иероглифы")
    pinyin = models.CharField(max_length=100, verbose_name="Пиньинь")
    translation = models.CharField(max_length=200, verbose_name="Перевод на русский")
    known = models.BooleanField(default=False, verbose_name="Изучено")
    example_sentence = models.TextField(blank=True, verbose_name="Пример предложения")
    example_translation = models.CharField(max_length=300, blank=True, verbose_name="Перевод примера")
    difficulty = models.IntegerField(default=1, choices=[(1, 'Легкий'), (2, 'Средний'), (3, 'Сложный')], verbose_name="Сложность")
    
    def __str__(self):
        return f"{self.chinese} ({self.pinyin}) - {self.translation}"

class TestResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    score = models.IntegerField(default=0)
    total_questions = models.IntegerField(default=10)
    time_taken = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Результат: {self.score}/{self.total_questions} за {self.time_taken}с"

class UserDictionary(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    word = models.ForeignKey(Word, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, verbose_name="Заметки")
    
    class Meta:
        unique_together = ['user', 'word']
        verbose_name_plural = "Пользовательские словари"
    
    def __str__(self):
        return f"{self.user.username} - {self.word.chinese}"