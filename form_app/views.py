from django.shortcuts import render
from django.views.generic import ListView, DetailView, View, FormView
from django.http import HttpResponse
from .forms import BookForm, CalculatorForm
from .models import Book

class MyBookFormView(FormView):

    template_name = 'main.html'
    form_class = Book

    def form_valid(self, form):
        book_title = form.cleaned_data['title']
        book_author = form.cleaned_data['author']

        book = Book(title= book_title, author= book_author)
        book.save()
        return render(self.request, 'main,html', {'form': form})
    
class AllBooks(ListView):
    template_name = 'main.html'
    model = Book
    context_object_name = 'book'


# class MyFormView(FormView):
#     template_name = 'main.html'
#     form_class = CalculatorForm

#     def form_valid(self, form):
#         a = form.cleaned_dara['number_1']
#         b = form.cleaned_dara['number_2']

#         return render(...)
    
#     def form_invalid(self, form):
#         return redirect('error-page')


# class MyView(View):
#     def get(self, request):
#         form = CalculatorForm()
#         return render(request, 'main.html', {'form': form})
    
#     def post(self, request):
#         form = CalculatorForm(request.POST)
#         if form.is_valid():
#             a = form.cleaned_data['number_1']
#             b = form.cleaned_data['number_2']
#             op = form.cleaned_data['operation']



# class MyAnotherView(View):

#     def dispatch(self, request, *args, **kwargs):
#         method = request.method
#         self.__getattribute__(method)(request, *args, **kwargs)

#     def get(self, request):
#         return render(request, self.template_name, self.get_context_data)

# class MyFormView(View):
#     def get(self, request):
#         return render(request, 'index.html')
    
#     def post(self, request):
#         firstNumber = int(request.POST.get('firstNumber'))
#         secondNumber = int(request.POST.get('secondNumber'))
#         action = request.POST.get('action')

#         result = 0 

#         match action:
#             case "+":
#                 result = firstNumber + secondNumber
#             case "-":
#                 result = firstNumber - secondNumber
#             case "*":
#                 result = firstNumber * secondNumber
#             case "/":
#                 if secondNumber == 0:
#                     result = "На ноль делить нельзя"
#                 else:
#                     result = firstNumber / secondNumber



#         return render(request, 'index.html', context={'result':result})

#task book
#  class MyListView(View):
#     model = None
#     template_name = None
#     context_object_name = None

#     def get_queryset(self):
#         return self.model.objects.all()
    
#     def get(self, request, *args, **kwargs):

#         context = {
#             self.context_object_name: self.get_queryset()
#         }

#         return HttpResponse(render(request, self.template_name, context))


# class MainPage(MyListView):
#     template_name = 'index.html'
#     model = Books
#     context_object_name = 'books'

#     def get_queryset(self):
#         return self.model.objects.filter(title__startswith='К')

# class AuthorPage(DetailView):
#     template_name = 'author.html'
#     model = Authors
#     context_object_name = 'author'