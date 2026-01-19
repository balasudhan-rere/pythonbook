from django.core.management.base import BaseCommand
from store.models import Book
from django.core.files.base import ContentFile
import requests

class Command(BaseCommand):
    help = 'Seeds database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')
        
        # Clear existing data
        Book.objects.all().delete()
        
        books_data = [
            {
                'title': 'The Great Gatsby',
                'author': 'F. Scott Fitzgerald',
                'description': 'A novel set in the Roaring Twenties, focusing on the mysterious millionaire Jay Gatsby and his obsession with Daisy Buchanan. A tale of wealth, love, and the American Dream.',
                'price': 499.00,
                'image_url': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&q=80&w=800',
                'is_featured': True
            },
            {
                'title': 'The Psychology of Money',
                'author': 'Morgan Housel',
                'description': 'Timeless lessons on wealth, greed, and happiness. Housel shares 19 short stories exploring the strange ways people think about money and teaches you how to make better sense of one of life’s most important topics.',
                'price': 399.00,
                'image_url': 'https://images.unsplash.com/photo-1554415707-6e8cfc93fe23?auto=format&fit=crop&q=80&w=800',
                'is_featured': True
            },
            {
                'title': 'Clean Code',
                'author': 'Robert C. Martin',
                'description': 'A Handbook of Agile Software Craftsmanship. Even bad code can function. But if code isn’t clean, it can bring a development organization to its knees.',
                'price': 2499.00,
                'image_url': 'https://images.unsplash.com/photo-1516116216624-53e697fedbea?auto=format&fit=crop&q=80&w=800',
                'is_featured': True
            },
            {
                'title': 'Zero to One',
                'author': 'Peter Thiel',
                'description': 'Notes on Startups, or How to Build the Future. If you want to build a better future, you must believe in secrets. The great secret of our time is that there are still uncharted frontiers to explore.',
                'price': 599.00,
                'image_url': 'https://images.unsplash.com/photo-1589829085413-56de8ae18c73?auto=format&fit=crop&q=80&w=800',
                'is_featured': True
            },
            {
                'title': 'Atomic Habits',
                'author': 'James Clear',
                'description': 'No matter your goals, Atomic Habits offers a proven framework for improving--every day. James Clear, one of the world\'s leading experts on habit formation, reveals practical strategies.',
                'price': 450.00,
                'image_url': 'https://images.unsplash.com/photo-1589829085413-56de8ae18c73?auto=format&fit=crop&q=80&w=800',
                'is_featured': False
            },
            {
                'title': 'Designing Data-Intensive Applications',
                'author': 'Martin Kleppmann',
                'description': 'The big ideas behind reliable, scalable, and maintainable systems. Data is at the center of many challenges in system design today. Difficult issues need to be figured out, such as scalability, consistency, reliability, efficiency, and maintainability.',
                'price': 2999.00,
                'image_url': 'https://images.unsplash.com/photo-1532012197267-da84d127e765?auto=format&fit=crop&q=80&w=800',
                'is_featured': False
            },
            {
                'title': 'Sapiens: A Brief History of Humankind',
                'author': 'Yuval Noah Harari',
                'description': 'From a renowned historian comes a groundbreaking narrative of humanity’s creation and evolution—a #1 international bestseller.',
                'price': 499.00,
                'image_url': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&q=80&w=800',
                'is_featured': True
            },
            {
                'title': 'Educated',
                'author': 'Tara Westover',
                'description': 'Born to survivalists in the mountains of Idaho, Tara Westover was seventeen the first time she set foot in a classroom. Her family was so isolated from mainstream society that there was no one to ensure the children received an education.',
                'price': 399.00,
                'image_url': 'https://images.unsplash.com/photo-1476275466078-4007374efbbe?auto=format&fit=crop&q=80&w=800',
                'is_featured': False
            },
            {
                'title': 'The Alchemist',
                'author': 'Paulo Coelho',
                'description': 'A classic novel about a shepherd boy named Santiago who travels from his homeland in Spain to the Egyptian desert in search of a treasure buried in the Pyramids.',
                'price': 299.00,
                'image_url': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&q=80&w=800',
                'is_featured': True
            },
            {
                'title': 'Thinking, Fast and Slow',
                'author': 'Daniel Kahneman',
                'description': 'The major New York Times bestseller that changes the way we think about thinking. Daniel Kahneman, the renowned psychologist and winner of the Nobel Prize in Economics, takes us on a groundbreaking tour of the mind.',
                'price': 499.00,
                'image_url': 'https://images.unsplash.com/photo-1589829085413-56de8ae18c73?auto=format&fit=crop&q=80&w=800',
                'is_featured': False
            },
            {
                'title': 'Rich Dad Poor Dad',
                'author': 'Robert T. Kiyosaki',
                'description': 'Rich Dad Poor Dad is Robert\'s story of growing up with two dads — his real father and the father of his best friend, his rich dad — and the ways in which both men shaped his thoughts about money and investing.',
                'price': 350.00,
                'image_url': 'https://images.unsplash.com/photo-1554415707-6e8cfc93fe23?auto=format&fit=crop&q=80&w=800',
                'is_featured': True
            },
            {
                'title': 'Dune',
                'author': 'Frank Herbert',
                'description': 'Set on the desert planet Arrakis, Dune is the story of the boy Paul Atreides, heir to a noble family tasked with ruling an inhospitable world where the only thing of value is the "spice" melange.',
                'price': 599.00,
                'image_url': 'https://images.unsplash.com/photo-1541963463532-d68292c34b19?auto=format&fit=crop&q=80&w=800',
                'is_featured': True
            }
        ]

        for book_data in books_data:
            image_url = book_data.pop('image_url')
            book = Book(**book_data)
            
            try:
                response = requests.get(image_url)
                if response.status_code == 200:
                    book.image.save(
                        f"{book.title.lower().replace(' ', '_')}.jpg",
                        ContentFile(response.content),
                        save=False
                    )
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'Could not download image for {book.title}: {e}'))
            
            book.save()
            self.stdout.write(self.style.SUCCESS(f'Created book: {book.title}'))

        self.stdout.write(self.style.SUCCESS('Successfully seeded database'))
