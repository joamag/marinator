#!/usr/bin/python
# -*- coding: utf-8 -*-

import os
import json
import shutil
import tempfile
import unittest

import marinator


class MarinatorTest(unittest.TestCase):

    def setUp(self):
        self.path = tempfile.mkdtemp()
        self.marinator = marinator.Marinator()

    def tearDown(self):
        shutil.rmtree(self.path)

    def test_join_pdfs(self):
        import PyPDF2

        first_path = self._build_pdf("first.pdf", pages=1)
        second_path = self._build_pdf("second.pdf", pages=2)
        target_path = os.path.join(self.path, "target.pdf")

        self.marinator.join_pdfs(target_path, [first_path, second_path])

        file = open(target_path, "rb")
        try:
            self.assertEqual(PyPDF2.PdfFileReader(file).getNumPages(), 3)
        finally:
            file.close()
        self.assertEqual(os.path.exists(first_path), False)
        self.assertEqual(os.path.exists(second_path), False)

    def test_join_pdfs_no_remove(self):
        source_path = self._build_pdf("source.pdf", pages=1)
        target_path = os.path.join(self.path, "target.pdf")

        self.marinator.join_pdfs(target_path, [source_path], remove=False)

        self.assertEqual(os.path.exists(target_path), True)
        self.assertEqual(os.path.exists(source_path), True)

    def test_load_config(self):
        file_path = os.path.join(self.path, "config.json")
        file = open(file_path, "wb")
        try:
            file.write(json.dumps(dict(brand="dummy", models=["a", "b"])).encode())
        finally:
            file.close()

        result = self.marinator.load_config(filename=file_path)

        self.assertEqual(result, dict(brand="dummy", models=["a", "b"]))

    def test_load_config_missing(self):
        file_path = os.path.join(self.path, "missing.json")
        self.assertRaises(IOError, self.marinator.load_config, filename=file_path)

    def test_validate_dimension(self):
        order = ["font", "color"]
        properties_m = dict(font=["arial"], color=["black", "gold"])

        result = self.marinator._validate_dimension(
            ("arial", "gold"), order, properties_m
        )
        self.assertEqual(result, True)

        result = self.marinator._validate_dimension(
            ("arial", "red"), order, properties_m
        )
        self.assertEqual(result, False)

        result = self.marinator._validate_dimension(("arial", "gold"), order, dict())
        self.assertEqual(result, False)

    def test_build_properties_m(self):
        result = self.marinator._build_properties_m(
            [
                dict(type="font", name="arial"),
                dict(type="color", name="black"),
                dict(type="color", name="gold"),
            ]
        )
        self.assertEqual(result, dict(font=["arial"], color=["black", "gold"]))

        result = self.marinator._build_properties_m([])
        self.assertEqual(result, dict())

    def _build_pdf(self, name, pages=1):
        import PyPDF2

        writer = PyPDF2.PdfFileWriter()
        for _index in range(pages):
            writer.addBlankPage(width=72, height=72)

        file_path = os.path.join(self.path, name)
        file = open(file_path, "wb")
        try:
            writer.write(file)
        finally:
            file.close()
        return file_path
