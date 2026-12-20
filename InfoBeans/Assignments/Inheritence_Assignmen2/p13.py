# 13. File Export System
# Problem Statement

# Application exports files in multiple formats.

# Create:

# abstract class Exporter

# Child:

# PDFExporter
# ExcelExporter
# CSVExporter
from abc import ABC, abstractmethod


class Exporter(ABC):

    @abstractmethod
    def export(self, filename):
        pass


class PDFExporter(Exporter):

    def export(self, filename):
        print(filename, "exported as PDF")


class ExcelExporter(Exporter):

    def export(self, filename):
        print(filename, "exported as Excel")


class CSVExporter(Exporter):

    def export(self, filename):
        print(filename, "exported as CSV")


filename = input("Enter filename: ")

exporters = [PDFExporter(), ExcelExporter(), CSVExporter()]

for exporter in exporters:
    exporter.export(filename)