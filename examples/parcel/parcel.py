"""Example program under test. The limit includes exactly 50 kilograms."""
import sys

grams = int(sys.stdin.read())
print("manual" if grams > 50000 else "standard")
