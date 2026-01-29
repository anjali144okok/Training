from django.shortcuts import render, redirect
from django.db.models import Q
from .forms import bookForm
from .models import book

# Create your views here.
def home(request):
    all_books = book.objects.all()
    return render(request, 'home.html', {'books': all_books})

def add_book(request):
    if request.method == 'POST':
        form = bookForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'addbook.html', {'form': bookForm(), 'success': True})
    else:
        form = bookForm()
    return render(request, 'addbook.html', {'form': form})

def view_book(request, book_id):
    try:
        book_obj = book.objects.get(id=book_id)
        return render(request, 'viewbook.html', {'book': book_obj})
    except book.DoesNotExist:
        return redirect('home')

def delete_book(request, book_id):
    try:
        book_obj = book.objects.get(id=book_id)
        book_obj.delete()
    except book.DoesNotExist:
        pass
    return redirect('home')

def search(request):
    query = request.GET.get('query', '')
    if query:
        books = book.objects.filter(
            Q(title__icontains=query) | Q(author__icontains=query) | Q(isbn__icontains=query)
        )
    else:
        books = book.objects.all()
    return render(request, 'search.html', {'books': books, 'query': query})

def page_not_found(request, exception=None):
    return redirect('home')