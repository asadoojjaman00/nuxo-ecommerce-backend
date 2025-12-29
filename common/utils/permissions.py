from rest_framework.permissions import BasePermission


# this role for admin | admin can access all permission
class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.role == 'admin'
    


# this permission for customer access control
class IsCustomer(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.role == 'customer'
    
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user