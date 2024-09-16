from django.urls import include, path
from rest_framework.routers import SimpleRouter
from .views import MySetViewSet, QuestionViewSet, AnswerViewSet, FeedbackViewSet

app_name = 'api_quizzes'

router = SimpleRouter()
router.register(r'sets', MySetViewSet, basename='sets')
router.register(
    r'sets/(?P<set_id>\d+)/questions',
    QuestionViewSet,
    basename='questions'
)
router.register(
    r'sets/(?P<set_id>\d+)/questions/(?P<question_id>\d+)/answers',
    AnswerViewSet,
    basename='answers'
)

router.register(
    r'sets/(?P<set_id>\d+)/questions/(?P<question_id>\d+)/feedback',
    FeedbackViewSet,
    basename='feedback'
)

urlpatterns = [
    path('', include(router.urls)),
]