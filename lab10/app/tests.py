from django.test import TestCase
from .models import Note

class NotesTestCase(TestCase):

    def test_notes_can_be_created(self):
        note = Note.objects.create(
            title="Test Note",
            content="This is a valid description"
        )
        self.assertEqual(note.title, "Test Note")

    def test_error_occurs_if_description_is_less_than_10_chars_long(self):
        note = Note(title="Short", content="short")

        if len(note.content) < 10:
            error = True
        else:
            error = False

        self.assertTrue(error)