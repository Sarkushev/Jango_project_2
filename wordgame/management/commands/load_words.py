from django.core.management.base import BaseCommand
from wordgame.models import Word

class Command(BaseCommand):
    help = 'Load basic Chinese words with examples'
    
    def handle(self, *args, **options):
        common_words = [
            {
                'chinese': '你好', 
                'pinyin': 'nǐ hǎo', 
                'translation': 'Привет',
                'example_sentence': '你好，我叫安娜。',
                'example_translation': 'Привет, меня зовут Анна.'
            },
            {
                'chinese': '谢谢', 
                'pinyin': 'xiè xiè', 
                'translation': 'Спасибо',
                'example_sentence': '谢谢你的帮助。',
                'example_translation': 'Спасибо за вашу помощь.'
            },
            {
                'chinese': '再见', 
                'pinyin': 'zài jiàn', 
                'translation': 'Пока',
                'example_sentence': '明天再见！',
                'example_translation': 'Увидимся завтра!'
            },
            {
                'chinese': '中国', 
                'pinyin': 'zhōng guó', 
                'translation': 'Китай',
                'example_sentence': '我喜欢中国。',
                'example_translation': 'Мне нравится Китай.'
            },
            {
                'chinese': '北京', 
                'pinyin': 'běi jīng', 
                'translation': 'Пекин',
                'example_sentence': '北京是中国的首都。',
                'example_translation': 'Пекин - столица Китая.'
            },
        ]
        
        for word_data in common_words:
            if not Word.objects.filter(chinese=word_data['chinese']).exists():
                Word.objects.create(**word_data)
                self.stdout.write(f"Добавлено слово: {word_data['chinese']}")
        
        self.stdout.write(self.style.SUCCESS('✅ База слов с примерами загружена!'))