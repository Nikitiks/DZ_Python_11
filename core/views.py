from django.shortcuts import render, redirect
from .models import Film
from .forms import FilmForm
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from datetime import datetime
from django.http import HttpResponseNotAllowed, HttpResponseNotFound
# Create your views here.

films = {

}
id = 0

def index(request):
    return render(request,"filmsPage.html",{"films": films.values()})

def formFilm(request):
    return render(request,"form-film.html",{"form":FilmForm()})

def postFilm(request):
    if request.method == "POST":
        filmForm = FilmForm(request.POST,request.FILES)
        if filmForm.is_valid():
            title = filmForm.cleaned_data['title_field']
            description = filmForm.cleaned_data['description_field']
            dateCreation = filmForm.cleaned_data['dateCreation_field']
            country = filmForm.cleaned_data['country_field']

            image = filmForm.cleaned_data['image_field']

            fs = FileSystemStorage(location=str(settings.BASE_DIR / "project/static/images"))
            file_type = image.name.split(".")[-1]
            file_name = fs.save(f"{datetime.timestamp(datetime.now())}.{file_type}", image)

            image_url = f"/static/images/{file_name}"

            global id, films
            id+=1
            films[id]=Film(id,title,description,dateCreation,country,image_url)

            return redirect("indexPage")
        else:
            return render(request, "form-film.html", {"form": filmForm})
    print("Error")
    return HttpResponseNotAllowed(["POST",])

def getFilm(request,id):

    try:

        film = films[id]
        return render(request,"filmDetail.html",{"film": film})
    except KeyError:
        return HttpResponseNotFound("Film not found")
    
    
