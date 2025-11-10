import heapq

# Node structure for Huffman Tree
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # For heap comparison (min-heap)
    def __lt__(self, other):
        return self.freq < other.freq

# Recursive function to generate Huffman codes
def generate_codes(root, code, code_map):
    if root is None:
        return

    # If leaf node (character)
    if root.left is None and root.right is None:
        code_map[root.char] = code
        print(f"{root.char}: {code}")
        return

    generate_codes(root.left, code + "0", code_map)
    generate_codes(root.right, code + "1", code_map)

# Main function to build Huffman tree and encode text
def huffman_encoding(text):
    if not text:
        print("Empty string provided.")
        return

    # Step 1: Count frequencies
    freq_map = {}
    for ch in text:
        freq_map[ch] = freq_map.get(ch, 0) + 1

    # Step 2: Create a priority queue of leaf nodes
    heap = []
    for ch, freq in freq_map.items():
        heapq.heappush(heap, Node(ch, freq))

    # Step 3: Build Huffman Tree
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node('\0', left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    root = heap[0]

    # Step 4: Generate Huffman codes
    print("\nHuffman Codes:")
    code_map = {}
    generate_codes(root, "", code_map)

    # Step 5: Encode the input text
    encoded_str = "".join(code_map[ch] for ch in text)
    print("\nEncoded string:", encoded_str)

# Run the program
if __name__ == "__main__":
    text = input("Enter text to encode using Huffman Encoding: ")
    huffman_encoding(text)
