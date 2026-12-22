import time

from django.core.management.base import BaseCommand
from django.utils import timezone

from notes.models import Note


class Command(BaseCommand):
    help = 'Marks notes as done, one second apart.'

    def handle(self, *args, **options):
        self.stdout.write('worker started')
        while True:
            note = Note.objects.filter(done_at=None).order_by('id').first()
            if note:
                note.done_at = timezone.now()
                note.save(update_fields=['done_at'])
                self.stdout.write(f'note {note.id} done')
            time.sleep(1)
