from django import forms

class FilmForm(forms.Form):
    title_field = forms.CharField(label="Title", widget=forms.widgets.TextInput(attrs={"class":"validate"}))

    description_field = forms.CharField(label="Description", widget=forms.widgets.Textarea(attrs={"class":"materialize-textarea validate"}))

    dateCreation_field = forms.DateField(label="Date of creation",input_formats=["%B %d, %Y", "%Y-%m-%d"], widget=forms.widgets.DateTimeInput(attrs={"class":"datepicker validate"}))

    country_field = forms.CharField(label="Country",widget=forms.widgets.TextInput(attrs={"class":"validate"}))

    image_field = forms.ImageField(label="Image")