from rest_framework.routers import SimpleRouter, DefaultRouter

from .views import BookViewSet, CategoryViewSet




router = DefaultRouter()
router.register('books', BookViewSet)
router.register('categorys', CategoryViewSet)



urlpatterns = router.urls