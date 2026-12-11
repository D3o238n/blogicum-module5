from django.urls import path

from .views import index, post_detail, category_posts


app_name = 'blog'


urlpatterns = [
    path('', index, name='index'),
    # Можно лучше:
    # В будущем у нас могут появиться еще маршруты использующие `id`,
    # лучше сразу дать имя `post_id`, чтобы не запутаться.
    path('posts/<int:id>/', post_detail, name='post_detail'),
    path('category/<slug:category_slug>/', category_posts,
         name='category_posts'),
]
