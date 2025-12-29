from django.contrib.auth.models import BaseUserManager

class UserManager(BaseUserManager):

    def create_user(self ,full_name, email, phone, password=None,  **extra_fields):
        if not full_name:
            raise ValueError("User must have an full name")
        if not email:
            raise ValueError("User must have an email")
        
        email = self.normalize_email(email)
        username = email.split('@')[0]
        
        role = extra_fields.pop('role', 'customer')

        user = self.model(
            full_name = full_name,
            email=email,
            username=username,
            phone = phone,
            role=role,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, full_name, email, phone, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', 'admin')


        if extra_fields.get('is_staff') is not True:
            raise ValueError("super user must have is_staff=True")
        if extra_fields.get('is_superuser') is not True:
            raise ValueError("super user must have is_superuser=True")
        if extra_fields.get('is_active') is not True:
            raise ValueError('super user must have is_active=True')
        
        return self.create_user(full_name, email, phone, password, **extra_fields)