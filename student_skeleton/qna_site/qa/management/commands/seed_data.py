"""
[과제 3] qa/management/commands/seed_data.py
TODO: 사용자 5명과 질문/답변을 자동 생성하는 management command를 완성하세요.
실행: python manage.py seed_data
"""
import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from qa.models import Question, Answer


class Command(BaseCommand):
    help = 'Create test users, questions, and answers'

    def handle(self, *args, **kwargs):
        # TODO: 사용자 5명 생성 (user1~user5, 비밀번호: test1234)
        for i in range(5):
            username = f'user{i+1}'
            if not User.objects.filter(username=username).exists():
                # TODO: User를 생성하세요
                # 힌트: User.objects.create_user(username=username, password='test1234')
                User.objects.create_user(username=username, password='test1234')
                self.stdout.write(f"Created user: {username}")

        users = list(User.objects.all())

        # 한국어 질문 데이터
        questions_data = [
            {
                'title': 'Django에서 모델 마이그레이션이 안 될 때 어떻게 하나요?',
                'content': 'makemigrations를 실행했는데 No changes detected라고 나옵니다. 해결 방법이 있을까요?',
                'answers': [
                    'python manage.py makemigrations 앱이름 으로 앱 이름을 명시적으로 지정해 보세요.',
                    'apps.py에서 앱 이름이 정확히 설정되어 있는지 확인해 보세요.',
                ],
            },
            # ... (나머지 데이터 생략)
        ]

        for qdata in questions_data:
            author = random.choice(users)
            # TODO: Question 객체를 생성하세요
            # 힌트: Question.objects.create(title=..., content=..., author=...)
            q = Question.objects.create(title=qdata['title'], content=qdata['content'], author=author)
            self.stdout.write(f"Created question: {q.title}")

            for ans_content in qdata['answers']:
                # TODO: Answer 객체를 생성하세요
                # 힌트: Answer.objects.create(question=q, content=..., author=...)
                Answer.objects.create(question=q, content=ans_content, author=random.choice(users))
                self.stdout.write(f"  -> Added answer")