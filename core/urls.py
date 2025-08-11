from rest_framework.routers import DefaultRouter
from .views import TaskViewSet

#Routers automatically generate URL patterns for your ViewSets
router = DefaultRouter()
router.register('tasks', TaskViewSet, basename = 'task')

urlpatterns = router.urls