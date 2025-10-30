from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from rest_framework.viewsets import ModelViewSet
from .customfiters import CustomOrderingFilter
from .models import Game, Track, Play_list, News, Post
from .forms import ContactForm, SubscriberForm, GameForm, TrackForm, Play_listForm, RegisterForm
from django.contrib import messages
from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination, CursorPagination, LimitOffsetPagination

from .permissions import IsAuthorOrReadOnly
from .serializers import TrackSerializer, NewsSerializer, PostSerializator


def home(request):
    return render(request, 'main/home.html')
def about(request):
        return render(request, 'main/about.html')
def my_movies(request):
    films = ['Интерстеллар', 'Начало', 'Матрица', '1+1', 'Шрек']
    return render(request, 'main/movies.html', {'movies': films})
def friends_view(requests):
    friends = [
    {'name': 'Анна', 'is_best': False},
    {'name': 'Иван', 'is_best': False},
    {'name': 'Олег', 'is_best': True},
    {'name': 'Саша', 'is_best': True},
    {'name': 'Женя', 'is_best': None},
]
    return render(requests, 'main/friends.html', {"friends":friends})
def future(request):
    return render(request, 'main/future.html')
def greet_user(request, username):
    return render(request,'main/greet.html',{"username":username})
def show_users(request):
    users = ['Alex', 'Olga', 'Maksim']
    return render(request, 'main/users.html', {'users': users})
def check_age(request):
    age = 17
    return render(request, 'main/age.html', {'age': age})
def hello_user(request, name):
    return render(request, 'main/hello.html', {'name': name})
def user_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        return render(request, 'main/result.html', {'name': name})
    return render(request, 'main/form.html')
def search_view(request):
    query = request.GET.get("query", "")  # "" — значение по умолчанию, если ничего не передано
    return render(request, "main/search.html", {"query": query})
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            return render(request, 'main/success.html', {"name":name})
    else:
        form =ContactForm()
    return render(request,'contact/contact.html', {'form': form})


def subscribe(request):
    if request.method == 'POST':
        form = SubscriberForm(request.POST)
        if form.is_valid():
            form.save()  # Сохраняет в БД
            return redirect('success')
    else:
        form = SubscriberForm()
    return render(request, 'main/subscribe.html', {'form': form})
def success(request):
    return render(request, 'main/success.html')


def game_list(request):
    games = Game.objects.all()
    return render(request, 'main/game_list.html', {'games': games})

def add_game(request):
    if request.method == 'POST':
        form = GameForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Игруха успешно добавлена!")
            # 💾 Сохраняем в БД
            return redirect('game_list')  # Укажи свою страницу успеха
    else:
        form = GameForm()

    return render(request, 'main/add_game.html', {'form': form})

def edit_game(request, pk):
    game = get_object_or_404(Game, pk=pk)
    form = GameForm(request.POST or None, instance=game)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('game_list')  # Или куда ты хочешь перекинуть
    return render(request, 'main/edit_game.html', {'form': form})

def add_mysic_list(request):
    if request.method == "POST":
        form = Play_listForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Трек успешно добавлен!")
            return redirect("play_list")
    else:
        form = Play_listForm
    return render(request, 'main/add_mysic_list.html', {"form":form})

def play_list(request):
    mysics = Play_list.objects.all()
    return render(request, 'main/play_list.html', {'mysics': mysics})

def edit_mysic_list(request, pk):
    mysic = get_object_or_404(Play_list, pk=pk)
    form = Play_listForm(request.POST or None, instance=mysic)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('play_list')  # Или куда ты хочешь перекинуть
    return render(request, 'main/edit_mysic_list.html', {'form': form})

class TrackListView(ListView):
    model = Track
    template_name = 'main/track_list.html'
    context_object_name = 'track'

class TrackDetailView(DetailView):
    model = Track
    template_name = 'main/track_detail.html'

class TrackCreateView(CreateView):
    model = Track
    form_class = TrackForm
    template_name = 'main/track_form.html'
    success_url = reverse_lazy('track_list')

class TrackUpdateView(UpdateView):
    model = Track
    form_class = TrackForm
    template_name = 'main/track_form.html'
    success_url = reverse_lazy('track_list')

class TrackDeleteView(DeleteView):
    model = Track
    template_name = 'main/track_confirm_delete.html'
    success_url = reverse_lazy('track_list')


class RegisterView(CreateView):
    model = User
    form_class = RegisterForm
    template_name = 'main/register.html'
    success_url = reverse_lazy("login")

def test_message_view(request):
    messages.success(request, "Это успешное сообщение!")
    messages.error(request, "А это ошибка!")
    return redirect("/")

class TrackViewSet(viewsets.ModelViewSet):
    queryset = Track.objects.all().order_by('-created_at')
    serializer_class = TrackSerializer

class NewsPagePaginatoin(PageNumberPagination):
    page_size = 2
    page_size_query_param = "page_size"
    max_page_size = 100

#class NewsLimitOffsetPagination(LimitOffsetPagination):
#    default_limit = 4
#    max_limit = 100

#class NewsCursorPagination(CursorPagination):
#    page_size = 2
#    ordering = ('-data_create', '-id')
class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.all()
    serializer_class = NewsSerializer
    pagination_class = NewsPagePaginatoin

    filter_backends = [filters.SearchFilter, CustomOrderingFilter]
    search_fields= ['content','title']
    ordering_fields  =['id','date','title','title_length']
    ordering = ['id']



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def sicret_data(request):
    return  Response({'massage':f'Привет {request.user.username}! Это серкретная информация  '})


class PostListCreateView(ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializator
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializator
    permission_classes= [IsAuthorOrReadOnly]