import os
from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class MySet(models.Model):
    name = models.CharField(max_length=200)
    pub_datetime = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sets')

    def __str__(self):
        return self.name


def get_upload_path(instance, filename):
    return os.path.join('images', 'questions', str(instance.set.name), filename)


class Question(models.Model):
    text = models.TextField()
    image = models.ImageField(blank=True, null=True, upload_to=get_upload_path)
    set = models.ForeignKey(MySet, on_delete=models.CASCADE, related_name='questions')

    def __str__(self):
        return self.text[:20]


class Answer(models.Model):
    text = models.TextField()
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text[:20]


class Feedback(models.Model):
    text = models.TextField()
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='feedback')

    def __str__(self):
        return self.text[:20]


class Sharing(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sharer')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipient')

    def __str__(self):
        return f'User: {self.user}, Author: {self.author}'
