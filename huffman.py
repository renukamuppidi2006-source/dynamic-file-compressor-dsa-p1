import heapq
from collections import Counter

from src.node import Node


class HuffmanCoding:

    def __init__(self):

        self.codes = {}

        self.reverse_codes = {}

    def build_frequency_table(self, text):

        return Counter(text)

    def build_heap(self, frequency):

        heap = []

        for char, freq in frequency.items():

            heapq.heappush(heap, Node(char, freq))

        return heap

    def build_tree(self, heap):

        while len(heap) > 1:

            left = heapq.heappop(heap)

            right = heapq.heappop(heap)

            merged = Node(None, left.freq + right.freq)

            merged.left = left

            merged.right = right

            heapq.heappush(heap, merged)

        return heap[0]

    def generate_codes(self, root, current_code=""):

        if root is None:

            return

        if root.char is not None:

            self.codes[root.char] = current_code

            self.reverse_codes[current_code] = root.char

        self.generate_codes(root.left, current_code + "0")

        self.generate_codes(root.right, current_code + "1")

    def encode(self, text):

        encoded = ""

        for ch in text:

            encoded += self.codes[ch]

        return encoded

    def decode(self, encoded):

        current = ""

        decoded = ""

        for bit in encoded:

            current += bit

            if current in self.reverse_codes:

                decoded += self.reverse_codes[current]

                current = ""

        return decoded