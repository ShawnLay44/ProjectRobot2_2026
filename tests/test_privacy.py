from __future__ import annotations

import unittest

from host.privacy import hash_face_record


class PrivacyTests(unittest.TestCase):
    def test_hash_is_deterministic(self) -> None:
        first = hash_face_record(1, "course-secret")
        second = hash_face_record(1, b"course-secret")
        self.assertEqual(first, second)
        self.assertEqual(len(first), 64)

    def test_different_face_ids_have_different_hashes(self) -> None:
        first = hash_face_record(0, "course-secret")
        second = hash_face_record(1, "course-secret")
        self.assertNotEqual(first, second)

    def test_different_keys_have_different_hashes(self) -> None:
        first = hash_face_record(0, "course-secret-a")
        second = hash_face_record(0, "course-secret-b")
        self.assertNotEqual(first, second)

    def test_rejects_invalid_values(self) -> None:
        with self.assertRaises(ValueError):
            hash_face_record(0, "")
        with self.assertRaises(ValueError):
            hash_face_record(-1, "course-secret")
        with self.assertRaises(TypeError):
            hash_face_record("0", "course-secret")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()

