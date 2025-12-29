from django.shortcuts import render,redirect,get_object_or_404
from .models import shortURL
import random
import string

# Create your views here.
# def index(request):
#     if request.method == "POST":
#         original_url = request.POST.get("original_url")
#         short_url = ''.join(random.choices(string.ascii_letters + string.digits, k=7))
#         shortURL.objects.create(original_url=original_url, short_url=short_url)
#         return redirect("index")
#     else:
#         urls = shortURL.objects.all()
#         return render(request, "index.html", {"urls": urls})

# def redirect_to_original(request, short_url):
#     url = get_object_or_404(shortURL, short_url=short_url)
#     return redirect(url.original_url)

# def home(request):
#     short_url = None
#     if request.method == "POST":
#         original_url = request.POST.get("original_url")
#         code = generate_unique_code()
#         ShortURL.objects.create(original_url=original_url, short_code=code)
#         short_url = request.build_absolute_uri('/') + code
#     return render(request, "home.html", {"short_url": short_url})

# def redirect_url(request, code):
#     url = get_object_or_404(ShortURL, short_code=code)
#     return redirect(url.original_url)


def generate_unique_code():
    while True:
        code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
        if not shortURL.objects.filter(short_code=code).exists():
            return code
        
def home(request):
    short_url=None
    if request.method=="POST":
        original_url=request.POST.get("original_url")
        code=generate_unique_code()
        shortURL.objects.create(original_url=original_url,short_code=code)
        short_url=request.build_absolute_uri('/')+code
    return render(request,"home.html",{"short_url":short_url})
def redirect_url(request, code):
    url_obj = get_object_or_404(shortURL, short_code=code)
    return redirect(url_obj.original_url)

