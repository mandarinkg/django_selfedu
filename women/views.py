from django.shortcuts import render, redirect

from django.http import HttpResponse
from django.urls import reverse

menu = ['О сайте', 'Контакт', 'Обратная связь']

class Myclass():
    def __init__(self, a, b):
        self.a = a
        self.b = b



def index(request):
    data = {
        'title': 'Главная страница',
        'menu': menu,
        'float': 29.8,
        'str': 'Hello World',
        'set': {12, 2, 2, 23},
        'dict': {'key_1':'value_1', 'key_2':'value_2'},
        'obj': Myclass,
    }

    return render(request, 'women/index.html', data)

def about(request):
    data = {'title': 'О нас'}
    return render(request, 'women/about.html', data)




def category_by_slug(request, cat_slug):
    if request.GET:
        print(request.GET)
    return HttpResponse(f'<h1> Стати по категориям </h1><p>slug: {cat_slug}</p>')


def archive(request, year):
    if year > 2023:
        uri = reverse('cats_slug', args=('sport',))
        return redirect(uri)