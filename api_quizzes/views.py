from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .serializers import SetSerializer, QuestionSerializer, AnswerSerializer, FeedbackSerializer
from rest_framework import viewsets
from rest_framework.parsers import FormParser, MultiPartParser, JSONParser
from .models import MySet, Question, Answer, Feedback, Sharing
from api_users.permissions import IsOwnerOrAdmin
from .permissions import IsAuthenticatedAndIsOwnerOrAdmin
from django.db.models import Q


class MySetViewSet(viewsets.ModelViewSet):
    serializer_class = SetSerializer
    permission_classes = [IsAuthenticatedAndIsOwnerOrAdmin]

    def get_queryset(self):
        if not self.request.user.is_authenticated:
            return MySet.objects.filter(Q(author__is_admin=True) | Q(author__is_staff=True))
        user = self.request.user
        return MySet.objects.filter(
            Q(author__is_admin=True) | Q(author__is_staff=True) | Q(author=user) | Q(author__recipient__user=user)
        )

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class QuestionViewSet(viewsets.ModelViewSet):
    serializer_class = QuestionSerializer
    parser_classes = [FormParser, MultiPartParser, JSONParser]
    permission_classes = [IsAuthenticatedAndIsOwnerOrAdmin]

    def get_queryset(self):

        set_id = self.kwargs.get('set_id')
        questions = get_object_or_404(MySet, id=set_id).questions.all()
        return questions

    def perform_create(self, serializer):
        print(self.kwargs)
        set_id = self.kwargs.get('set_id')
        myset = get_object_or_404(MySet, id=set_id)
        serializer.save(set=myset)


class AnswerViewSet(viewsets.ModelViewSet):
    serializer_class = AnswerSerializer
    permission_classes = [IsAuthenticatedAndIsOwnerOrAdmin]

    def get_queryset(self):
        question_id = self.kwargs.get('question_id')
        answers = get_object_or_404(Question, id=question_id).answers.all()
        return answers

    def perform_create(self, serializer):
        print("Self kwargs!", self.kwargs)
        question_id = self.kwargs.get('question_id')
        question = get_object_or_404(Question, id=question_id)
        serializer.save(question=question)


class FeedbackViewSet(viewsets.ModelViewSet):
    serializer_class = FeedbackSerializer
    permission_classes = [IsAuthenticatedAndIsOwnerOrAdmin]

    def get_queryset(self):
        question_id = self.kwargs.get('question_id')
        feedback = get_object_or_404(Question, id=question_id).feedback.all()
        return feedback

    def perform_create(self, serializer):
        question_id = self.kwargs.get('question_id')
        question = get_object_or_404(Question, id=question_id)
        serializer.save(question=question)
