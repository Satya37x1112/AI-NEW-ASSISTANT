#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Structure for Huffman Tree Node
struct Node {
    int data;
    struct Node *left, *right;
};

// Create a new node
struct Node* newNode(int data) {
    struct Node* temp = (struct Node*)malloc(sizeof(struct Node));
    temp->data = data;
    temp->left = temp->right = NULL;
    return temp;
}

// Min-Heap structure
struct MinHeap {
    int size;
    int capacity;
    struct Node** array;
};

// Swap two nodes in heap
void swapNode(struct Node** a, struct Node** b) {
    struct Node* t = *a;
    *a = *b;
    *b = t;
}

// Heapify
void minHeapify(struct MinHeap* minHeap, int idx) {
    int smallest = idx;
    int left = 2 * idx + 1;
    int right = 2 * idx + 2;

    if (left < minHeap->size && minHeap->array[left]->data < minHeap->array[smallest]->data)
        smallest = left;

    if (right < minHeap->size && minHeap->array[right]->data < minHeap->array[smallest]->data)
        smallest = right;

    if (smallest != idx) {
        swapNode(&minHeap->array[smallest], &minHeap->array[idx]);
        minHeapify(minHeap, smallest);
    }
}

// Create minHeap of given capacity
struct MinHeap* createMinHeap(int capacity) {
    struct MinHeap* minHeap = (struct MinHeap*)malloc(sizeof(struct MinHeap));
    minHeap->size = 0;
    minHeap->capacity = capacity;
    minHeap->array = (struct Node**)malloc(capacity * sizeof(struct Node*));
    return minHeap;
}

// Extract min
struct Node* extractMin(struct MinHeap* minHeap) {
    struct Node* temp = minHeap->array[0];
    minHeap->array[0] = minHeap->array[minHeap->size - 1];
    minHeap->size--;
    minHeapify(minHeap, 0);
    return temp;
}

// Insert node in heap
void insertMinHeap(struct MinHeap* minHeap, struct Node* node) {
    minHeap->size++;
    int i = minHeap->size - 1;
    while (i && node->data < minHeap->array[(i - 1) / 2]->data) {
        minHeap->array[i] = minHeap->array[(i - 1) / 2];
        i = (i - 1) / 2;
    }
    minHeap->array[i] = node;
}

// Build minHeap from given freq[]
struct MinHeap* buildMinHeap(int freq[], int n) {
    struct MinHeap* minHeap = createMinHeap(n);
    for (int i = 0; i < n; i++)
        minHeap->array[i] = newNode(freq[i]);
    minHeap->size = n;
    // heapify all non-leaf nodes
    for (int i = (minHeap->size - 1) / 2; i >= 0; i--)
        minHeapify(minHeap, i);
    return minHeap;
}

// Build Huffman Tree
struct Node* buildHuffmanTree(int freq[], int n) {
    struct Node *left, *right, *top;
    struct MinHeap* minHeap = buildMinHeap(freq, n);

    while (minHeap->size > 1) {
        left = extractMin(minHeap);
        right = extractMin(minHeap);

        top = newNode(left->data + right->data);
        top->left = left;
        top->right = right;

        insertMinHeap(minHeap, top);
    }
    return extractMin(minHeap);
}

// Preorder traversal to get codes
void preOrder(struct Node* root, char* arr, int top) {
    if (root->left) {
        arr[top] = '0';
        preOrder(root->left, arr, top + 1);
    }

    if (root->right) {
        arr[top] = '1';
        preOrder(root->right, arr, top + 1);
    }

    // Leaf node
    if (!root->left && !root->right) {
        arr[top] = '\0';
        printf("%s ", arr);
    }
}

int main() {
    char s[] = "abcdef";
    int freq[] = {5, 9, 12, 13, 16, 45};
    int n = strlen(s);

    struct Node* root = buildHuffmanTree(freq, n);

    char arr[100];
    preOrder(root, arr, 0);

    return 0;
}
gt                                                                                                                                                                                                                                        xxx