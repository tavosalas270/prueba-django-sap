from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone

class UserManager(BaseUserManager):
    """
    Custom manager for User model with email as unique identifier.
    """

    def create_user(self, username, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The email is required")
        if not username:
            raise ValueError("The username is required")
        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password) 
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(username, email, password, **extra_fields)

class Users(AbstractBaseUser, PermissionsMixin):
    """
    Represents the application users
    
    Attributes:
        id (BigAutoField): Primary key for the user instance.
        name (CharField): User's full name.
        username (CharField): Unique username used for login.
        email (EmailField): Unique email address.
        date_joined (DateTimeField): Date and time when the user was created.
        is_active (BooleanField): Indicates if the user account is active.
        is_staff (BooleanField): Grants access to Django admin.
    """
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=30)
    username = models.CharField(max_length=10, unique=True)
    email = models.EmailField(unique=True)
    date_joined = models.DateTimeField(default=timezone.now)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    class Meta:
        """
        The Meta class provides additional options for the model.
        """
        db_table = "users"