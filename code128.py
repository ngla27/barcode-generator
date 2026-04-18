import os
import barcode
from barcode.writer import ImageWriter

data = "CODE-123"
file_path = "output/code128"

code128 = barcode.get_barcode_class('code128')
my_barcode = code128(data)

filename = my_barcode.save(file_path)
print(f"Barcode saved as: {filename}")