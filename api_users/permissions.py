from rest_framework import permissions

class IsOwnerOrAuthenticated(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.is_authenticated:
            return (
                    request.method in permissions.SAFE_METHODS
                    or obj == request.user
            )
        return False


class IsOwnerOrAdmin(permissions.BasePermission):
    message = 'You must be the author of this object.'

    def has_object_permission(self, request, view, obj):
        print('obj', obj)
        if request.user.is_authenticated:
            return (
                    request.user.is_admin
                    or request.user.is_staff
                    or obj.author == request.user
            )
        return request.method in permissions.SAFE_METHODS