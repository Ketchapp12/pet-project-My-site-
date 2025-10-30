from django.contrib.auth import views as auth_views
from django.urls import path, include, re_path
from rest_framework import permissions

from . import views
from .views import contact_view, PostListCreateView, PostDetailView
from .views import TrackListView, TrackDetailView,TrackCreateView, TrackUpdateView,TrackDeleteView,RegisterView
from django.contrib import admin
from .views import TrackViewSet, NewsViewSet, sicret_data
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from  rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView
from drf_yasg import openapi
from drf_yasg.views import get_schema_view


schema_view = get_schema_view(
    openapi.Info(
        title='My Api',
        default_version = 'v1',
        description='Документация API',
        terms_of_service='https://www.google.com/policies/terms/',
        contact=openapi.Contact(email='golyb661@gmail.com'),
        license=openapi.License(name='Team Malafia squad'),
    ),
    public= True,
    permission_classes=(permissions.AllowAny,),
)





router = DefaultRouter()
router.register(r'tracks', TrackViewSet, basename ='track')
router.register(r'news', NewsViewSet, basename='news')


urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name ='about'),
    path('movies/', views.my_movies, name = 'movies' ),
    path('friends/', views.friends_view, name = 'friends'),
    path('future/', views.future, name='future'),
    path('user/<str:username>', views.greet_user, name = 'greet_user'),
    path('users/', views.show_users, name='show_users'),
    path('age/', views.check_age, name='check_age'),
    path('hello/<str:name>', views.hello_user),
    path('form/', views.user_form, name='user_form'),
    path('search/', views.search_view, name='search'),
    path('contact/', contact_view, name='contact'),
    path('subscribe/', views.subscribe, name ='subscribe'),
    path('success/', views.success, name='success'),
    path('games/', views.game_list, name='game_list'),
    path('edit/<int:pk>/', views.edit_game, name='edit_game'),
    path('add/', views.add_game, name='add_game'),
    path('add_mysic_list/',views.add_mysic_list, name = 'add_mysic_list'),
    path('edit_mysic_list/<int:pk>/', views.edit_mysic_list, name='edit_mysic_list'),
    path('play_list/', views.play_list, name='play_list'),
    #path('', TrackListView.as_view(), name='track_list'),
    #path('track/add/', TrackCreateView.as_view(), name='track_add'),
    #path('track/<int:pk>/edit/', TrackUpdateView.as_view(), name='track_edit'),
    #path('track/<int:pk>/delete/', TrackDeleteView.as_view(), name='track_delete'),
    path('register/', RegisterView.as_view(), name = 'register'),
    path('login/', auth_views.LoginView.as_view(template_name="main/login.html"), name = 'login'),
    path('logout/', auth_views.LogoutView.as_view(next_page="/"), name="logout"),
    path('admin/', admin.site.urls),
    path('api/',include(router.urls)),#включить потом для рендера
    path('secret/', sicret_data, name= 'secret'),
    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),
    path('api/token/', TokenObtainPairView.as_view(), name = 'token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('posts/', PostListCreateView.as_view(), name = 'post'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name = 'post_detail'),
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
