import unittest
from src.student import create_student, search_student


class TestCreateStudent(unittest.TestCase):
    def test_create_student_with_valid_data(self):
        student = create_student("Ali Ben Salah", "ali@example.com")
        self.assertEqual(student["name"], "Ali Ben Salah")
        self.assertEqual(student["email"], "ali@example.com")

    def test_name_is_required(self):
        with self.assertRaises(ValueError):
            create_student("", "ali@example.com")

    def test_email_is_required(self):
        with self.assertRaises(ValueError):
            create_student("Ali Ben Salah", "")
    def test_email_is_normalized(self):
        student = create_student("Ali Ben Salah", " ALI@EXAMPLE.COM ")
        self.assertEqual(student["email"], "ali@example.com")

    def test_invalid_email_is_rejected(self):
        with self.assertRaises(ValueError):
            create_student("Ali Ben Salah", "invalid-email")

    def test_phone_is_optional(self):
        student = create_student("Ali Ben Salah", "ali@example.com")
        self.assertIsNone(student["phone"])

    def test_phone_is_stored(self):
        student = create_student("Ali Ben Salah", "ali@example.com", " 20123456 ")
        self.assertEqual(student["phone"], "20123456")     

    def test_blank_phone_is_none(self):
        student = create_student("Ali Ben Salah", "ali@example.com", "   ")
        self.assertIsNone(student["phone"])
        
class TestSearchStudent(unittest.TestCase):
    def setUp(self):
        self.students = [
            create_student("Ali Ben Salah", "ali@example.com"),
            create_student("Sara Trabelsi", "sara@example.com"),
        ]

    def test_search_with_result(self):
        result = search_student(self.students, "Sara")
        self.assertEqual(result, [self.students[1]])

    def test_search_without_result(self):
        self.assertEqual(search_student(self.students, "Omar"), [])

    def test_search_is_case_insensitive(self):
        result = search_student(self.students, "ALI")
        self.assertEqual(result, [self.students[0]])

    def test_search_with_blank_keyword(self):
        self.assertEqual(search_student(self.students, "   "), [])    
if __name__ == "__main__":
    unittest.main()
    