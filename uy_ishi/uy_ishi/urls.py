"""
URL configuration for uy_ishi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from operator import index

from django.contrib import admin
from django.urls import path

from django.urls import path
from django.contrib import admin
from django.http import HttpResponse, HttpRequest

# 1
def index(request):
    return HttpResponse('<h1 style="color: black;">FUTBOLL sahifasidasiz</h1>')

#2
def about(request):
    return HttpResponse('<h1 style="color: red; ">Internet — bu butun dunyo bo‘ylab kompyuterlar <br>'
                        ' va qurilmalarni bog‘laydigan global tarmoqdir.<br> '
                        'U orqali odamlar ma’lumot almashadi, muloqot qiladi<br> '
                        'va turli xizmatlardan foydalanadi. Internet zamonaviy <br>'
                        'hayotning muhim qismiga aylangan.</h1>')

# 3
def futboll(request):
    return HttpResponse('<h3 style="color: blue; "> <a href="https://www.liverpoolfc.com/" target="_blank">  '
                        'Liverpool FC <br> </a> — Angliyaning Liverpool<br>'
                        ' shahrida joylashgan mashhur futbol klubi.<br>'
                        ' U 1892-yilda tashkil topgan va dunyodagi<br>'
                        ' eng kuchli jamoalardan biri hisoblanadi.</h3>')

# 4


def kloop(request):
    return HttpResponse(
        '<h4 style="color: darkblue;">'
        'Jürgen Klopp — zamonaviy futbolning eng mashhur va ta’sirli murabbiylaridan biri.<br>'
        '<br>'
        '🧠 Kim u?<br>'
        'Germaniyalik murabbiy<br>'
        'Juda emotsional va energiyaga boy uslubga ega<br>'
        '“gegenpressing” (raqibdan to‘pni tez qaytarib olish) falsafasi bilan mashhur<br>'
        '<br>'
        '🔴 Liverpool davri<br>'
        'Liverpool FC ni 2015–2024 yillarda boshqargan.<br>'
        '<br>'
        'U davrda:<br>'
        '🏆 Premier League chempioni (2019–20)<br>'
        '🏆 UEFA Champions League g‘olibi (2019)<br>'
        '🏆 FA Cup va boshqa sovrinlar<br>'
        '<br>'
        '👉 Eng muhim: u Liverpoolni yana top darajaga olib chiqdi.<br>'
        '<br>'
        '🔥 Uslubi<br>'
        'Tezkor pressing ⚡<br>'
        'Kuchli jamoaviy ruh 💪<br>'
        'Hujumkor futbol ⚽<br>'
        '<br>'
        '❤️ Nega muxlislar yaxshi ko‘radi?<br>'
        'Samimiy va ochiq xarakter<br>'
        'Futbolchilarga ishonch beradi<br>'
        'Jamoani “oila”ga aylantiradi<br>'
        '</h3>'
    )
# 5
def slot(request):
    return HttpResponse('<h3 style="color: orange; "> 📊 Slot davridagi holat<br>'
    '1-mavsumida zo‘r chiqdi — hatto Premier League yutgan 🔥<br>'
    'Lekin hozir (2025–26 mavsum):<br>'
    'natijalar pasayib ketgan<br>'
    'jamoa ochko yo‘qotyapti<br>'
    'TOP-4 (Champions League) uchun kurash qiyinlashgan</h3>')

def soon(request):
    return HttpResponse('<h2>Liverpool Transferlari: “Salohdan Keyingi” Davr Boshlanmoqda<br>'
    '“Mening klublarimdagi eng yaxshi mavsumlarimdan birini o‘tkazdim...<br>'
    'Ammo hammamiz bilamizki, har bir narsaning oxiri bor.<br>'
    'Men “Liverpul” bilan xayrlashish vaqtim kelganini his qilyapman.”<br>'
    '– Mohamed Salohning 2026-yil mart oyida qilgan bu bayonoti<br>'
    '“qizillar” uchun yangi davr boshlanishini anglatadi.<br>'
    '9 yil va 255 gol saralagan afsona ketayotgan bir paytda,<br>'
    'klub transfer bozoriga ulkan qadam tashlashga tayyorlanmoqda.</h2>')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name="index"),
    path('futboll/', futboll, name="futboll"),
    path('kloop/', kloop, name="kloop"),
    path('slot/', slot, name="slot"),
    path('soon/', soon, name="soon"),
    path('about/', about, name="about")
]