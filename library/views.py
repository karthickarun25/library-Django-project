from django.shortcuts import render, get_object_or_404, redirect
from .models import Book, Booking

def home(request):
    books = Book.objects.all()
    return render(request, 'library/home.html', {'books': books})


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if not book.available:
        return render(request, 'library/booked.html', {'book': book})

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']

        Booking.objects.create(
            book=book,
            user_name=name,
            user_email=email
        )

        book.available = False
        book.save()

        return redirect('home')

    return render(request, 'library/book_detail.html', {'book': book})
