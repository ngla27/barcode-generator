from barcode import EAN13
from barcode.writer import ImageWriter

data = '123456789012'
filename = 'output/ean13.png'

with open(filename, 'wb') as f:
    EAN13(data, writer=ImageWriter()).write(f)

print(f"EAN-13 Barcode saved as: {filename}")