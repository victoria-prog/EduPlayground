from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.relations import SlugRelatedField
from django.forms.fields import ImageField
from .models import MySet, Question, Answer, Feedback
from drf_extra_fields.fields import Base64ImageField


class FeedbackSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(required=False)

    class Meta:
        model = Feedback
        fields = ('id', 'text')


class AnswerSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(required=False)

    class Meta:
        model = Answer
        fields = ('id', 'text', 'is_correct')


class QuestionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, required=True)
    feedback = FeedbackSerializer(many=True, allow_null=True, required=False)

    class Meta:
        model = Question
        fields = ('id', 'image', 'text', 'answers', 'feedback')

    def update(self, instance, validated_data):
        instance.text = validated_data.get('text', instance.text)
        instance.image = validated_data.get('image', instance.image)
        instance.save()
        answers = validated_data.pop('answers')
        feedback = validated_data.pop('feedback', None)
        list_of_feedback, list_of_answers = [], []
        for answer in answers:
            new_answer = get_object_or_404(Answer, pk=answer.get('id'))
            new_answer.text = answer.get('text', new_answer.text)
            new_answer.is_correct = answer.get('is_correct', new_answer.is_correct)
            new_answer.save()
            list_of_answers.append(new_answer)
        instance.answers.set(list_of_answers)
        if feedback:
            for f in feedback:
                new_feedback = get_object_or_404(Feedback, pk=f.get('id'))
                new_feedback.text = f.get('text', new_feedback.text)
                new_feedback.save()
                list_of_feedback.append(new_feedback)
                instance.feedback.set(list_of_feedback)

            print('instance.feedback', instance.feedback)
        return instance

    def create(self, validated_data):
        answers = validated_data.pop('answers', None)
        feedback = validated_data.pop('feedback', None)
        question = Question.objects.create(**validated_data)
        for answer in answers:
            text = answer.get('text')
            is_correct = answer.get('is_correct', False)
            new_answer = Answer.objects.create(question=question, text=text, is_correct=is_correct)
            question.answers.add(new_answer)
        if feedback:
            for f in feedback:
                new_feedback = Feedback.objects.create(question=question, text=f.get('text'))
                question.feedback.add(new_feedback)
        return question

    def validate(self, data):
        print('Validation!')
        if not data.get('answers'):
            raise serializers.ValidationError(
                'Please add at least one answer')
        return data


class SetSerializer(serializers.ModelSerializer):
    # author = serializers.PrimaryKeyRelatedField(read_only=True, default=serializers.CurrentUserDefault())

    class Meta:
        model = MySet
        fields = ('id', 'name',)

    def validate(self, data):
        print('set validation')
        name = data.get("name")
        author = self.context['request'].user
        if self.context['request'].method == 'POST':
            name_exists = MySet.objects.filter(
                    author=author, name=name
                ).exists()
            if name_exists:
                raise serializers.ValidationError(
                    'You already have a set with this name')
            return data
