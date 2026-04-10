from rest_framework import serializers
from app.models import *

class TaskMS(serializers.ModelSerializer):
    class Meta:
        model=Task
        fields='__all__'