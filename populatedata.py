from typing import Any
from django.core.management.base import BaseCommand
from app.models import Post

class Command(BaseCommand):  # Must be 'Command'
    help = "This command will populate the database with data"

    def handle(self, *args: Any, **options: Any):
        titles = [
            "The Great Gatsby",
            "To Kill a Mockingbird",
            "1984",
            "Pride and Prejudice",
            "The Catcher in the Rye",
            "The Lord of the Rings",
            "The Hobbit",
            "Fahrenheit 451",
            "Brave New World",
            "The Picture of Dorian Gray",
        ]

        authors = [
            "F. Scott Fitzgerald",
            "Harper Lee",
            "George Orwell",
            "Jane Austen",
            "J.D. Salinger",
            "J.R.R. Tolkien",
            "J.R.R. Tolkien",
            "Ray Bradbury",
            "Aldous Huxley",
            "Oscar Wilde",
        ]

        for title, author in zip(titles, authors):
            Post.objects.create(title=title, content=author)
            self.stdout.write(self.style.SUCCESS(f"Added: {title}"))

        self.stdout.write(self.style.SUCCESS("Successfully populated the database."))
