from rest_framework import permissions
from .models import Question, MySet, Feedback, Answer

class IsAuthenticatedAndIsOwnerOrAdmin(permissions.BasePermission):

    def has_permission(self, request, view):
        return request.user.is_authenticated or request.method in permissions.SAFE_METHODS

    def has_object_permission(self, request, view, obj):
        if isinstance(obj, MySet):
            author = obj.author
        elif isinstance(obj, Question):
            print('obj.set.author', obj.set.author)
            author = obj.set.author
        elif isinstance(obj, Answer) or isinstance(obj, Feedback):
            print('obj.question.set.author', obj.question.set.author)
            author = obj.question.set.author
        if request.user.is_authenticated:
            return (
                    request.method in permissions.SAFE_METHODS
                    or author == request.user
                    or request.user.is_admin
            )
        return False
