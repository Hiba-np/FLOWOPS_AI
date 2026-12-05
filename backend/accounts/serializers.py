from rest_framework import serializers
from .models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from audit_logs.utils import create_audit_log

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields=['id','username','email','role','phone_number','profile_picture','updated_at',]
        read_only_fields = ['id', 'updated_at','role']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField( write_only=True )
    password2 = serializers.CharField( write_only=True)
    class Meta:
        model = User
        fields = [ 'username', 'email','password','password2', 'phone_number',]
    def create(self, validated_data):
            validated_data.pop('password2')
            return User.objects.create_user(**validated_data)
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {"password": "Passwords do not match."}
            )
        return attrs


class UserRoleUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['role']
    def validate_role(self, value):
        if value not in ['MANAGER', 'EMPLOYEE']:
            raise serializers.ValidationError(
                "Role must be MANAGER or EMPLOYEE.")
        return value


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        create_audit_log(
            user=self.user,
            action='LOGIN',
            module='ACCOUNTS',
            description=f"User {self.user.username} logged in successfully.",
            ip_address=self.context['request'].META.get('REMOTE_ADDR')
        )

        return data
   