from django import forms


class CalculatorForm(forms.Form):
    number_1 = forms.FloatField(label="Первое число")
    operation = forms.ChoiceField(choices={'plus': '+', 'minus': '-', 'umnogenie': '*', 'delenie': '/'})
    number_2 = forms.FloatField(label="Второе число")

class BookForm(forms.Form):
    title = forms.CharField(label="Название книги")
    author = forms.CharField(label="Автор")