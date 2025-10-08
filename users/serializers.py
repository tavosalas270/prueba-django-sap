from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import Users

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = Users
        fields = ['name', 'username', 'email', 'password']
        extra_kwargs = {'username': {'validators': []}, 'email': {'validators': []}}

    def validate(self, attrs):
        username = attrs.get('username')
        email = attrs.get('email')

        if Users.objects.filter(username=username).exists() or Users.objects.filter(email=email).exists():
            raise serializers.ValidationError({
                "message": "Username or email already exists."
            })
        return attrs

    def validate_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters.")
        return value

    def create(self, validated_data):
        return Users.objects.create_user(**validated_data)
    
class LoginSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        identifier = attrs.get('username')
        password = attrs.get('password')

        user = Users.objects.filter(username=identifier).first() or Users.objects.filter(email=identifier).first()

        if user is None or not user.check_password(password):
            raise serializers.ValidationError({"message": "Invalid credentials."})

        data = super().validate({'username': user.username, 'password': password})
        data['message'] = "Login successful!"
        return data