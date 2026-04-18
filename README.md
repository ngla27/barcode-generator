# Setup
brew install pipx
pipx install poetry

# Package Installation
poetry install

# Run
poetry run python code128.py
poetry run python generate_png.py
poetry run python ean13.py

# Output
Barcode outputs to folder ./output