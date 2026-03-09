from rest_framework import generics, permissions
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsOwnerOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend

class TaskListCreateAPIView(generics.ListCreateAPIView):
    """
    GET  → List all tasks (only the logged-in user's tasks)
    POST → Create a new task
    """
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only return tasks owned by the current user
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        # Automatically set the owner as the logged-in user
        serializer.save(owner=self.request.user)


class TaskRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    → Retrieve a task (owned by the user)
    PUT    → Update a task
    PATCH  → Partial update
    DELETE → Delete a task
    """
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        # Only allow access to tasks owned by the current user
        return Task.objects.filter(owner=self.request.user)
    
    
class TaskListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'due_date']  # Users can filter by these fields

    def get_queryset(self):
        # Only return tasks owned by the current user
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)    