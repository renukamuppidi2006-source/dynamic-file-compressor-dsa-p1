from src.huffman import HuffmanCoding


def compress_file(path):

    with open(path, "r", encoding="utf-8") as file:

        text = file.read()

    huffman = HuffmanCoding()

    frequency = huffman.build_frequency_table(text)

    heap = huffman.build_heap(frequency)

    root = huffman.build_tree(heap)

    huffman.generate_codes(root)

    encoded_text = huffman.encode(text)

    return encoded_text, huffman