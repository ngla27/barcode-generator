import barcode
from barcode.writer import ImageWriter

data = "CODE-123"
file_path = 'output/code128'

CODE = barcode.get_barcode_class('code128')
my_barcode = CODE(data, writer=ImageWriter())
options = {
    'module_width': 0.2,
    'module_height': 15.0,
    'font-size': 10,
    'text_distance': 5.0,
    'quiet_zone': 6.5
}

filename = my_barcode.save(file_path, options)
print(f"PNG Barcode saved as: {filename}")