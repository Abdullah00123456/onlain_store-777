from django.shortcuts import render

from news.models import News


def news_list(request):
    news = News.objects.order_by('-created_at')
    return render(request, 'news/news_list.html',context={'news': news})

