import os

from src.compressor import compress_file
from src.decompressor import decompress_file

INPUT_FILE = "input/sample.txt"

# Compress
encoded_text, huffman = compress_file(INPUT_FILE)

# Read original text
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    original_text = file.read()

# Frequency Table
frequency = huffman.build_frequency_table(original_text)

print("\n" + "=" * 50)
print("FREQUENCY TABLE")
print("=" * 50)

for char, freq in sorted(frequency.items()):
    print(f"{repr(char):10} -> {freq}")

# Huffman Codes
print("\n" + "=" * 50)
print("HUFFMAN CODES")
print("=" * 50)

for char, code in sorted(huffman.codes.items()):
    print(f"{repr(char):10} -> {code}")

# Original Text
print("\n" + "=" * 50)
print("ORIGINAL TEXT")
print("=" * 50)

print(original_text)

# Encoded Data
print("\n" + "=" * 50)
print("ENCODED DATA")
print("=" * 50)

print(encoded_text)

# Decode
decoded_text = decompress_file(encoded_text, huffman)

# Save decompressed file
os.makedirs("decompressed", exist_ok=True)

with open(
    "decompressed/output.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(decoded_text)

# Decoded Text
print("\n" + "=" * 50)
print("DECODED TEXT")
print("=" * 50)

print(decoded_text)

# Compression Report
original_size = os.path.getsize(INPUT_FILE)
compressed_size = len(encoded_text) // 8

print("\n" + "=" * 50)
print("COMPRESSION REPORT")
print("=" * 50)

print(f"Original Size   : {original_size} bytes")
print(f"Compressed Size : {compressed_size} bytes")
print(f"Compression Ratio : {compressed_size/original_size:.2f}")

if original_text == decoded_text:
    print("\n✓ Verification Successful")
    print("Original and Decoded files are identical")
else:
    print("\n✗ Verification Failed")

print("\nOutput saved in decompressed/output.txt")