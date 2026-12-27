// DSA

/*
╔════════════════════════════════════════╗
║                                        ║
║   ██████╗      ███████╗      █████╗    ║
║   ██╔══██╗     ██╔════╝     ██╔══██╗   ║
║   ██║  ██║     ███████╗     ███████║   ║
║   ██║  ██║     ╚════██║     ██╔══██║   ║
║   ██████╔╝     ███████║     ██║  ██║   ║
║   ╚═════╝      ╚══════╝     ╚═╝  ╚═╝   ║
║                                        ║
╚════════════════════════════════════════╝

# content covered 👇

String Basics
array (linear, 2D, jagged, dynamic)
stack
tower of hanoi
queue (linear,ciruclar,priority)
linked list (singly,doubly,circular) (stack and queue using linked list) (polynomial representation using linked list)
sorting (bubble, selection, insertion, merge, quick, counting, radix, heap)
searching (linear, binary)
sorting and searching in linked list
tree (binary tree, binary search tree, AVL tree, B tree, B+ tree, red black tree)
hashing (linear probing, quadratic probing, double hashing, seperate chaining)
graph (traversal(DFS & BFS),directed,undirected, weighted, unweighted)
shortest path (dijkstra, bellman ford, floyd warshall)
minimum spanning tree (kruskal, prim)
dynamic programming (ordering matrix chain multiplication, knapsack)
randomized algorithms (skip list, greedy algorithms)
huffman coding
backtracking (n queens, rat in a maze)
*/

// ASCII values of characters

// a=97 to z=122
// A=65 to Z=90

// how to get a ASCII value of a character

#include <iostream>
using namespace std;
int main()
{
    char c = 'a';
    int asciiValue = (int)c;
    cout << "ASCII value of " << c << " is: " << asciiValue << endl;
    return 0;
}

// how to get a character from ASCII value

#include <iostream>
using namespace std;
int main()
{
    int asciiValue = 97;
    char c = (char)asciiValue;
    cout << "Character for ASCII value " << asciiValue << " is: " << c << endl;
    return 0;
}

// Array

// linear array

#include <iostream>
using namespace std;
int main()
{
    int arr[5] = {1, 2, 3, 4, 5};
    for (int i = 0; i < 5; i++)
    {
        cout << arr[i] << " ";
    }
    return 0;
}

// 2D array

#include <iostream>
using namespace std;
int main()
{
    int arr[2][3] = {{1, 2, 3}, {4, 5, 6}};
    for (int i = 0; i < 2; i++)
    {
        for (int j = 0; j < 3; j++)
        {
            cout << arr[i][j] << " ";
        }
        cout << endl;
    }
    return 0;
}

// jagged array

#include <iostream>
using namespace std;
int main()
{
    int rows = 3;
    int *arr[rows];
    arr[0] = new int[2]{1, 2};
    arr[1] = new int[3]{3, 4, 5};
    arr[2] = new int[1]{6};

    for (int i = 0; i < rows; i++)
    {
        for (int j = 0; j < (i + 2); j++)
        {
            cout << arr[i][j] << " ";
        }
        cout << endl;
    }

    // Free memory
    for (int i = 0; i < rows; i++)
    {
        delete[] arr[i];
    }

    return 0;
}

// dynamic array

#include <iostream>
using namespace std;
int main()
{
    int size;
    cout << "Enter the size of the array: ";
    cin >> size;

    int *arr = new int[size];

    cout << "Enter " << size << " elements: ";
    for (int i = 0; i < size; i++)
    {
        cin >> arr[i];
    }

    cout << "You entered: ";
    for (int i = 0; i < size; i++)
    {
        cout << arr[i] << " ";
    }
    cout << endl;

    delete[] arr; // Free the allocated memory
    return 0;
}

// Stack

#include <iostream>
using namespace std;
void push(int s[], int &top, int val)
{
    top++;
    s[top] = val;
}
void pop(int s[], int &top)
{
    if (top < 0)
    {
        cout << "Stack is empty\n";
        return;
    }
    cout << "Popped element: " << s[top] << endl;
    top--;
}
void peek(int s[], int top)
{
    if (top < 0)
    {
        cout << "Stack is empty\n";
        return;
    }
    cout << "Top element: " << s[top] << endl;
}
void display(int s[], int top)
{
    if (top < 0)
    {
        cout << "Stack is empty\n";
        return;
    }
    cout << "Stack elements: ";
    for (int i = top; i >= 0; i--)
    {
        cout << s[i] << " ";
    }
    cout << endl;
}
int main()
{
    int s[5];
    int top = -1;
    push(s, top, 10);
    push(s, top, 20);
    push(s, top, 30);
    peek(s, top);
    display(s, top);
    pop(s, top);
    peek(s, top);
    display(s, top);
}

// tower of Hanoi

#include <iostream>
using namespace std;
void hanoi(int n, char source, char auxillary, char destination)
{
    if (n == 1)
    {
        cout << "Move disk 1 from " << source << " to " << destination << endl;
        return;
    }
    hanoi(n - 1, source, destination, auxillary);
    cout << "Move disk " << n << " from " << source << " to " << destination << endl;
    hanoi(n - 1, auxillary, source, destination);
]
}
int main()
{
    int n = 3;               // number of disks
    hanoi(n, 'A', 'B', 'C'); // A is source, B is auxiliary, C is destination
}

// Queue

#include <iostream>
using namespace std;
void enqueue(int q[], int &rear, int val)
{
    rear++;
    q[rear] = val;
}
void dequeue(int q[], int &front, int rear)
{
    if (front > rear)
    {
        cout << "Queue is empty\n";
        return;
    }
    cout << "Dequeued element: " << q[front] << endl;
    front++;
}
int main()
{
    int q[5];
    int front = 0, rear = -1;
    enqueue(q, rear, 10);
    enqueue(q, rear, 20);
    enqueue(q, rear, 30);
    dequeue(q, front, rear);
    dequeue(q, front, rear);
    dequeue(q, front, rear);
    dequeue(q, front, rear);
}

// circular queue

#include <iostream>
using namespace std;
#define SIZE 5
int q[SIZE];
int front = -1, rear = -1;
void enqueue(int elem)
{
    if ((front == 0 && rear == SIZE - 1) || (rear == (front - 1 + SIZE) % SIZE))
    {
        cout << "Queue is full\n";
    }
    else if (front == -1)
    {
        front = rear = 0;
        q[rear] = elem;
    }
    else
    {
        rear = (rear + 1) % SIZE;
        q[rear] = elem;
    }
}

void dequeue()
{
    if (front == -1)
        cout << "Queue is empty\n";
    else
    {
        cout << "deleted element = " << q[front] << endl;
        if (front == rear)
        {
            // Queue has only one element
            front = rear = -1;
        }
        else
        {
            front = (front + 1) % SIZE;
        }
    }
}
// Display the queue
void display()
{
    if (front == -1)
        cout << "Queue is empty\n";
    else
    {
        cout << "Queue elements: ";

        for (int i = front;; i = (i + 1) % SIZE)
        {
            cout << q[i] << " ";
            if (i == rear)
                break;
        }
        cout << endl;
    }
}
int main()
{

    enqueue(10);
    enqueue(20);
    enqueue(30);
    enqueue(40);
    enqueue(50); // Queue is full
    display();
    dequeue();
    dequeue();
    enqueue(60);
    enqueue(70);
    display();
}

// queue using linked list
#include <iostream>
using namespace std;
struct Node
{
    int data;
    Node *next;
};
void enqueue(Node *&rear, Node *&front, int val)
{
    Node *nn = new Node();
    nn->data = val;
    nn->next = NULL;
    if (rear == NULL)
    {
        rear = front = nn;
        return;
    }
    rear->next = nn;
    rear = nn;
}
void dequeue(Node *&front, Node *&rear)
{
    if (front == NULL)
    {
        cout << "Queue is empty\n";
        return;
    }
    cout << "Dequeued element: " << front->data << endl;
    Node *temp = front;
    front = front->next;
    if (front == NULL)
    {
        rear = NULL;
    }
    delete temp;
}
void display(Node *front)
{
    if (front == NULL)
    {
        cout << "Queue is empty\n";
        return;
    }
    cout << "Queue elements: ";
    Node *temp = front;
    while (temp != NULL)
    {
        cout << temp->data << " ";
        temp = temp->next;
    }
    cout << endl;
}
int main()
{
    Node *front = NULL;
    Node *rear = NULL;
    enqueue(rear, front, 10);
    enqueue(rear, front, 20);
    enqueue(rear, front, 30);
    display(front);
    dequeue(front, rear);
    display(front);
    dequeue(front, rear);
    display(front);
    dequeue(front, rear);
    display(front);
}

// merging 2 queues

#include <iostream>
using namespace std;
void enqueue(int q[], int &rear, int val)
{
    rear++;
    q[rear] = val;
}
void merge(int q1[], int q2[], int &rear1, int &rear2, int q3[], int &rear3)
{
    int i = 0, j = 0;
    while (i <= rear1 && j <= rear2)
    {
        if (q1[i] < q2[j])
        {
            enqueue(q3, rear3, q1[i]);
            i++;
        }
        else
        {
            enqueue(q3, rear3, q2[j]);
            j++;
        }
    }
    while (i <= rear1)
    {
        enqueue(q3, rear3, q1[i]);
        i++;
    }
    while (j <= rear2)
    {
        enqueue(q3, rear3, q2[j]);
        j++;
    }
}
int main()
{
    int q1[5] = {1, 3, 5, 7, 9};
    int q2[5] = {2, 4, 6, 8, 10};
    int rear1 = 4, rear2 = 4;
    int q3[10];
    int rear3 = -1;
    merge(q1, q2, rear1, rear2, q3, rear3);
    cout << "Merged queue: ";
    for (int i = 0; i <= rear3; i++)
    {
        cout << q3[i] << " ";
    }
}

// linked list

#include <iostream>
using namespace std;
struct Node
{
    int data;
    Node *next;
};
void insert(Node *&head, int val)
{
    Node *nn = new Node();
    nn->data = val;
    nn->next = head;
    head = nn;
}
void display(Node *head)
{
    Node *temp = head;
    while (temp != NULL)
    {
        cout << temp->data << " ";
        temp = temp->next;
    }
    cout << endl;
}
int main()
{
    Node *head = NULL;
    insert(head, 10);
    insert(head, 20);
    insert(head, 30);
    display(head);
}

// doubly linked list

#include <iostream>
using namespace std;
struct Node
{
    int data;
    Node *prev;
    Node *next;
};
void insert(Node *&head, int val)
{
    Node *nn = new Node();
    nn->data = val;
    nn->prev = NULL;
    nn->next = head;
    if (head != NULL)
    {
        head->prev = nn;
    }
    head = nn;
}
void display(Node *head)
{
    Node *temp = head;
    while (temp != NULL)
    {
        cout << temp->data << " ";
        temp = temp->next;
    }
    cout << endl;
}
int main()
{
    Node *head = NULL;
    insert(head, 10);
    insert(head, 20);
    insert(head, 30);
    display(head);
}

// circular linked list

#include <iostream>
using namespace std;
struct Node
{
    int data;
    Node *next;
};
void insert(Node *&head, int val)
{
    Node *nn = new Node();
    nn->data = val;
    if (head == NULL)
    {
        nn->next = nn;
        head = nn;
        return;
    }
    Node *temp = head;
    while (temp->next != head)
    {
        temp = temp->next;
    }
    temp->next = nn;
    nn->next = head;
}
void display(Node *head)
{
    if (head == NULL)
    {
        cout << "List is empty\n";
        return;
    }
    Node *temp = head;
    do
    {
        cout << temp->data << " ";
        temp = temp->next;
    } while (temp != head);
    cout << endl;
}
int main()
{
    Node *head = NULL;
    insert(head, 10);
    insert(head, 20);
    insert(head, 30);
    display(head);
}

// stack using linked list

#include <iostream>
using namespace std;
struct Node
{
    int data;
    Node *next;
};
void push(Node *&top, int val)
{
    Node *nn = new Node();
    nn->data = val;
    nn->next = top;
    top = nn;
}
void pop(Node *&top)
{
    if (top == NULL)
    {
        cout << "Stack is empty\n";
        return;
    }
    cout << "Popped element: " << top->data << endl;
    Node *temp = top;
    top = top->next;
    delete temp;
}
void peek(Node *top)
{
    if (top == NULL)
    {
        cout << "Stack is empty\n";
        return;
    }
    cout << "Top element: " << top->data << endl;
}
void display(Node *top)
{
    if (top == NULL)
    {
        cout << "Stack is empty\n";
        return;
    }
    cout << "Stack elements: ";
    Node *temp = top;
    while (temp != NULL)
    {
        cout << temp->data << " ";
        temp = temp->next;
    }
    cout << endl;
}
int main()
{
    Node *top = NULL;
    push(top, 10);
    push(top, 20);
    push(top, 30);
    peek(top);
    display(top);
    pop(top);
    peek(top);
    display(top);
}

// merge 2 sorted linked lists

#include <iostream>
using namespace std;
struct Node
{
    int data;
    Node *next;
};
Node *merge(Node *l1, Node *l2)
{
    if (l1 == NULL)
        return l2;
    if (l2 == NULL)
        return l1;
    if (l1->data < l2->data)
    {
        l1->next = merge(l1->next, l2);
        return l1;
    }
    else
    {
        l2->next = merge(l1, l2->next);
        return l2;
    }
}
void display(Node *head)
{
    Node *temp = head;
    while (temp != NULL)
    {
        cout << temp->data << " ";
        temp = temp->next;
    }
    cout << endl;
}
int main()
{
    Node *l1 = new Node();
    l1->data = 1;
    l1->next = new Node();
    l1->next->data = 3;
    l1->next->next = new Node();
    l1->next->next->data = 5;
    l1->next->next->next = NULL;

    Node *l2 = new Node();
    l2->data = 2;
    l2->next = new Node();
    l2->next->data = 4;
    l2->next->next = new Node();
    l2->next->next->data = 6;
    l2->next->next->next = NULL;

    Node *mergedList = merge(l1, l2);
    cout << "Merged linked list: ";
    display(mergedList);
}

// merge 2 sorted arrays

#include <iostream>
using namespace std;
void merge(int arr1[], int arr2[], int n1, int n2, int arr3[])
{
    int i = 0, j = 0, k = 0;
    while (i < n1 && j < n2)
    {
        if (arr1[i] < arr2[j])
        {
            arr3[k] = arr1[i];
            i++;
        }
        else
        {
            arr3[k] = arr2[j];
            j++;
        }
        k++;
    }
    while (i < n1)
    {
        arr3[k] = arr1[i];
        i++;
        k++;
    }
    while (j < n2)
    {
        arr3[k] = arr2[j];
        j++;
        k++;
    }
}
int main()
{
    int arr1[] = {1, 3, 5, 7, 9};
    int arr2[] = {2, 4, 6, 8, 10};
    int n1 = sizeof(arr1) / sizeof(arr1[0]);
    int n2 = sizeof(arr2) / sizeof(arr2[0]);
    int arr3[n1 + n2];
    merge(arr1, arr2, n1, n2, arr3);
    cout << "Merged array: ";
    for (int i = 0; i < n1 + n2; i++)
        cout << arr3[i] << " ";
}

// polynomial representation using linked list

#include <iostream>
using namespace std;

// Node to store coefficient and exponent
struct Node
{
    int coefficient;
    int exponent;
    Node *next;
};

// Function to create a new node
Node *createNode(int coefficient, int exponent)
{
    Node *newNode = new Node;
    newNode->coefficient = coefficient;
    newNode->exponent = exponent;
    newNode->next = NULL;
    return newNode;
}

// Function to insert a node at the end
void insert(Node *&head, int coefficient, int exponent)
{
    Node *newNode = createNode(coefficient, exponent);

    if (head == NULL)
    {
        head = newNode;
        return;
    }

    Node *temp = head;
    while (temp->next != NULL)
        temp = temp->next;

    temp->next = newNode;
}

// Function to calculate polynomial value
int evaluate(Node *head, int x)
{
    int sum = 0;

    while (head != NULL)
    {
        int power = 1;

        // Calculate x^exponent
        for (int i = 0; i < head->exponent; i++)
            power *= x;

        sum += head->coefficient * power;

        head = head->next;
    }

    return sum;
}

int main()
{
    Node *head = NULL;
    int x;

    // Polynomial: 5X^3 + 4X^2 + 10X + 12
    insert(head, 5, 3);
    insert(head, 4, 2);
    insert(head, 10, 1);
    insert(head, 12, 0);

    cout << "Enter the value of X: ";
    cin >> x;

    cout << "Polynomial: 5X^3 + 4X^2 + 10X + 12" << endl;
    cout << "Value of X = " << x << endl;

    int result = evaluate(head, x);

    cout << "Sum = " << result << endl;

    return 0;
}

// Sorting

// quick sort

#include <iostream>
using namespace std;
int part(int arr[], int l, int h)
{
    int p = arr[h];
    int i = l - 1;
    for (int j = l; j < h; j++)
    {
        if (arr[j] < p)
        {
            i += 1;
            swap(arr[i], arr[j]);
        }
    }
    swap(arr[i + 1], arr[h]);
    return i + 1;
}
void quick(int arr[], int l, int h)
{
    if (l < h)
    {
        int pi = part(arr, l, h);
        quick(arr, l, pi - 1);
        quick(arr, pi + 1, h);
    }
}
int main()
{
    int arr[] = {10, 80, 30, 90, 40, 50, 70};
    int n = sizeof(arr) / sizeof(arr[0]);
    quick(arr, 0, n - 1);
    cout << "Sorted array: ";
    for (int i = 0; i < n; i++)
    {
        cout << arr[i] << " ";
    }
}

// selection sort

#include <iostream>
using namespace std;
void selection(int arr[], int n)
{
    for (int i = 0; i < n - 1; i++)
    {
        int min_idx = i;
        for (int j = i + 1; j < n; j++)
        {
            if (arr[j] < arr[min_idx])
            {
                min_idx = j;
            }
        }
        swap(arr[i], arr[min_idx]);
    }
}

// bubble sort

void bubble(int arr[], int n)
{
    for (int i = 0; i < n - 1; i++)
    {
        for (int j = 0; j < n - i - 1; j++)
        {
            if (arr[j] > arr[j + 1])
            {
                swap(arr[j], arr[j + 1]);
            }
        }
    }
}

// insertion sort

void insertion(int arr[], int n)
{
    for (int i = 1; i < n; i++)
    {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key)
        {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = key;
    }
}

// heap sort

#include <iostream>
using namespace std;
void heapify(int arr[], int n, int i) // heapify = process of converting a binary tree into a heap data structure
{
    int largest = i;
    int l = 2 * i + 1;
    int r = 2 * i + 2;
    if (l < n && arr[l] > arr[largest])
        largest = l;
    if (r < n && arr[r] > arr[largest])
        largest = r;
    if (largest != i)
    {
        swap(arr[i], arr[largest]);
        heapify(arr, n, largest);
    }
}
void heapSort(int arr[], int n)
{
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(arr, n, i);

    for (int i = n - 1; i > 0; i--)
    {
        swap(arr[0], arr[i]);
        heapify(arr, i, 0);
    }
}
int main()
{
    int arr[] = {12, 11, 13, 5, 6, 7};
    int n = sizeof(arr) / sizeof(arr[0]);
    heapSort(arr, n);
    cout << "Sorted array: ";
    for (int i = 0; i < n; i++)
        cout << arr[i] << " ";
}

// radix sort

int getMax(int arr[], int n)
{
    int mx = arr[0];
    for (int i = 1; i < n; i++)
        if (arr[i] > mx)
            mx = arr[i];
    return mx;
}
void countSort(int arr[], int n, int exp)
{
    int output[n]; // output array
    int i, count[10] = {0};

    for (i = 0; i < n; i++)
        count[(arr[i] / exp) % 10]++;

    for (i = 1; i < 10; i++)
        count[i] += count[i - 1];

    for (i = n - 1; i >= 0; i--)
    {
        output[--count[(arr[i] / exp) % 10]] = arr[i];
    }

    for (i = 0; i < n; i++)
        arr[i] = output[i];
}
void radix(int arr[], int n)
{
    int m = getMax(arr, n);
    for (int exp = 1; m / exp > 0; exp *= 10)
        countSort(arr, n, exp);
}
int main()
{
    int arr[] = {170, 45, 75, 90, 802, 24, 2, 66};
    int n = sizeof(arr) / sizeof(arr[0]);
    radix(arr, n);
    cout << "Sorted array: ";
    for (int i = 0; i < n; i++)
        cout << arr[i] << " ";
}

// merge sort

#include <iostream>
using namespace std;
void merge(int arr[], int l, int m, int h)
{
    int n1 = m - l + 1;
    int n2 = h - m;
    int L[n1], R[n2];
    for (int i = 0; i < n1; i++)
        L[i] = arr[l + i];
    for (int j = 0; j < n2; j++)
        R[j] = arr[m + 1 + j];
    int i = 0, j = 0, k = l;
    while (i < n1 && j < n2)
    {
        if (L[i] <= R[j])
        {
            arr[k] = L[i];
            i++;
        }
        else
        {
            arr[k] = R[j];
            j++;
        }
        k++;
    }
    while (i < n1)
    {
        arr[k] = L[i];
        i++;
        k++;
    }
    while (j < n2)
    {
        arr[k] = R[j];
        j++;
        k++;
    }
}
void mergeSort(int arr[], int l, int h)
{
    if (l < h)
    {
        int m = l + (h - l) / 2;
        mergeSort(arr, l, m);
        mergeSort(arr, m + 1, h);
        merge(arr, l, m, h);
    }
}
int main()
{
    int arr[] = {38, 27, 43, 3, 9, 82, 10};
    int n = sizeof(arr) / sizeof(arr[0]);
    mergeSort(arr, 0, n - 1);
    cout << "Sorted array: ";
    for (int i = 0; i < n; i++)
        cout << arr[i] << " ";
}

// heap sort

#include <iostream>
using namespace std;
void heapify(int arr[], int n, int i)
{
    int largest = i;
    int l = 2 * i + 1;
    int r = 2 * i + 2;
    if (l < n && arr[l] > arr[largest])
        largest = l;
    if (r < n && arr[r] > arr[largest])
        largest = r;
    if (largest != i)
    {
        swap(arr[i], arr[largest]);
        heapify(arr, n, largest);
    }
}
void heapSort(int arr[], int n)
{
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(arr, n, i);
    for (int i = n - 1; i > 0; i--)
    {
        swap(arr[0], arr[i]);
        heapify(arr, i, 0);
    }
}
int main()
{
    int arr[] = {12, 11, 13, 5, 6, 7};
    int n = sizeof(arr) / sizeof(arr[0]);
    heapSort(arr, n);
    cout << "Sorted array: ";
    for (int i = 0; i < n; i++)
        cout << arr[i] << " ";
}

// counting sort

#include <iostream>
using namespace std;
void countSort(int arr[], int n)
{
    int output[n];
    int count[256] = {0};
    for (int i = 0; i < n; i++)
        count[arr[i]]++;
    for (int i = 1; i < 256; i++)
        count[i] += count[i - 1];
    for (int i = n - 1; i >= 0; i--)
    {
        output[count[arr[i]] - 1] = arr[i];
        count[arr[i]]--;
    }
    for (int i = 0; i < n; i++)
        arr[i] = output[i];
}
int main()
{
    int arr[] = {4, 2, 2, 8, 3, 3, 1};
    int n = sizeof(arr) / sizeof(arr[0]);
    countSort(arr, n);
    cout << "Sorted array: ";
    for (int i = 0; i < n; i++)
        cout << arr[i] << " ";
}

// Searching

// binary search

#include <iostream>
using namespace std;
int binarysearch(int arr[], int l, int h, int key)
{
    if (l > h)
    {
        return -1;
    }
    int mid = l + (h - l) / 2;
    if (arr[mid] == key)
    {
        return mid;
    }
    else if (arr[mid] > key)
    {
        return binarysearch(arr, l, mid - 1, key);
    }
    else
    {
        return binarysearch(arr, mid + 1, h, key);
    }
}
int main()
{
    int arr[] = {2, 4, 6, 8, 10};
    int n = sizeof(arr) / sizeof(arr[0]);
    int key = 6;
    int result = binarysearch(arr, 0, n - 1, key);
    if (result != -1)
    {
        cout << "Element found at index: " << result << endl;
    }
    else
    {
        cout << "Element not found in the array\n";
    }
}

// linear search

#include <iostream>
using namespace std;

int linearSearch(int arr[], int n, int key)
{
    for (int i = 0; i < n; i++)
    {
        if (arr[i] == key)
        {
            return i;
        }
    }
    return -1;
}

int main()
{
    int arr[] = {2, 4, 6, 8, 10};
    int n = sizeof(arr) / sizeof(arr[0]);
    int key = 6;
    int result = linearSearch(arr, n, key);
    if (result != -1)
    {
        cout << "Element found at index: " << result << endl;
    }
    else
    {
        cout << "Element not found in the array\n";
    }
}

// Tree

// Binary Search Tree (BST)

#include <stdlib.h>
#include <iostream>
using namespace std;
struct bst
{
    int data;
    struct bst *l;
    struct bst *r;
};
struct bst *insert(struct bst *root, int val)
{
    struct bst *nn = (struct bst *)malloc(sizeof(struct bst));
    nn->data = val;
    nn->l = NULL;
    nn->r = NULL;

    if (root == NULL)
    {
        return nn;
    }

    if (val < root->data)
    {
        root->l = insert(root->l, val);
    }
    else
    {
        root->r = insert(root->r, val);
    }
    return root;
}
struct bst *min(struct bst *n)
{
    while (n->l != NULL)
    {
        n = n->l;
    }
    return n;
}

struct bst *deletenode(struct bst *root, int key)
{
    if (root == NULL)
    {
        return root;
    }

    if (key < root->data)
    {
        root->l = deletenode(root->l, key);
    }
    else if (key > root->data)
    {
        root->r = deletenode(root->r, key);
    }
    else
    {
        if (root->l == NULL)
        {
            struct bst *temp = root->r;
            free(root);
            return temp;
        }
        else if (root->r == NULL)
        {
            struct bst *temp = root->l;
            free(root);
            return temp;
        }
        // node with 2 kids
        struct bst *temp = min(root->r);
        root->data = temp->data;
        root->r = deletenode(root->r, temp->data);
    }
    return root;
}

void inorder(struct bst *root)
{
    if (root == NULL)
    {
        return;
    }
    inorder(root->l);
    cout << root->data << " ";
    inorder(root->r);
}

void preorder(struct bst *root)
{
    if (root == NULL)
    {
        return;
    }
    cout << root->data << " ";
    preorder(root->l);
    preorder(root->r);
}

void postorder(struct bst *root)
{
    if (root == NULL)
    {
        return;
    }
    postorder(root->l);
    postorder(root->r);
    cout << root->data << " ";
}
int main()
{
    struct bst *root = NULL;
    root = insert(root, 50);
    root = insert(root, 30);
    root = insert(root, 20);
    root = insert(root, 40);
    root = insert(root, 70);
    root = insert(root, 60);
    root = insert(root, 80);

    cout << "Inorder traversal: ";
    inorder(root);
    cout << "\nPreorder traversal: ";
    preorder(root);
    cout << "\nPostorder traversal: ";
    postorder(root);
    cout << "\nDeleting 20\n";
    root = deletenode(root, 20);
    cout << "Inorder traversal after deletion: ";
    inorder(root);
    cout << "\nDeleting 30\n";
    root = deletenode(root, 30);
    cout << "Inorder traversal after deletion: ";
    inorder(root);
}

// bst with string

#include <iostream>
#include <queue>
using namespace std;

struct Node
{
    string data;
    Node *left;
    Node *right;

    Node(string val)
    {
        data = val;
        left = right = NULL;
    }
};

// Insert
Node *insert(Node *root, string val)
{
    if (!root)
        return new Node(val);

    if (val < root->data)
        root->left = insert(root->left, val);
    else
        root->right = insert(root->right, val);

    return root;
}

// Find min (for deletion)
Node *findMin(Node *root)
{
    while (root->left)
        root = root->left;
    return root;
}

// Delete
Node *deleteNode(Node *root, string key)
{
    if (!root)
        return NULL;

    if (key < root->data)
        root->left = deleteNode(root->left, key);
    else if (key > root->data)
        root->right = deleteNode(root->right, key);
    else
    {
        // 0 or 1 child
        if (!root->left)
            return root->right;
        if (!root->right)
            return root->left;

        // 2 children
        Node *temp = findMin(root->right);
        root->data = temp->data;
        root->right = deleteNode(root->right, temp->data);
    }
    return root;
}

// Traversals
void inorder(Node *root)
{
    if (!root)
        return;
    inorder(root->left);
    cout << root->data << " ";
    inorder(root->right);
}

void preorder(Node *root)
{
    if (!root)
        return;
    cout << root->data << " ";
    preorder(root->left);
    preorder(root->right);
}

void postorder(Node *root)
{
    if (!root)
        return;
    postorder(root->left);
    postorder(root->right);
    cout << root->data << " ";
}

int main()
{
    Node *root = NULL;

    string arr[] = {"judy", "mary", "bill", "alice", "tom", "fred", "jane", "joe"};

    for (string s : arr)
        root = insert(root, s);

    cout << "Before Deletion:\n";
    inorder(root);
    cout << endl;
    preorder(root);
    cout << endl;
    postorder(root);
    cout << endl;

    // deletions
    root = deleteNode(root, "alice");
    root = deleteNode(root, "mary");
    root = deleteNode(root, "judy");
    root = deleteNode(root, "fred");

    cout << "\nAfter Deletion:\n";
    inorder(root);
    cout << endl;
    preorder(root);
    cout << endl;
    postorder(root);
    cout << endl;
}

// AVL Tree (self-balancing BST)

#include <stdlib.h>
#include <iostream>
using namespace std;

struct avl
{
    int data;
    int height;
    struct avl *l;
    struct avl *r;
};

int height(struct avl *n)
{
    if (n == NULL)
    {
        return 0;
    }
    return n->height;
}

int max(int a, int b)
{
    return (a > b) ? a : b;
}

int getbalance(struct avl *n)
{
    if (n == NULL)
    {
        return 0;
    }
    return height(n->l) - height(n->r);
}

struct avl *rightrotate(struct avl *y)
{
    struct avl *x = y->l;
    struct avl *t2 = x->r;

    // perform rotation
    x->r = y;
    y->l = t2;

    // update heights (y first, it's now lower)
    y->height = max(height(y->l), height(y->r)) + 1;
    x->height = max(height(x->l), height(x->r)) + 1;

    return x; // new root of this subtree
}

struct avl *leftrotate(struct avl *x)
{
    struct avl *y = x->r;
    struct avl *t2 = y->l;

    // perform rotation
    y->l = x;
    x->r = t2;

    // update heights
    x->height = max(height(x->l), height(x->r)) + 1;
    y->height = max(height(y->l), height(y->r)) + 1;

    return y; // new root of this subtree
}

struct avl *insert(struct avl *root, int val)
{
    // 1. normal BST insert
    if (root == NULL)
    {
        struct avl *nn = (struct avl *)malloc(sizeof(struct avl));
        nn->data = val;
        nn->l = NULL;
        nn->r = NULL;
        nn->height = 1;
        return nn;
    }

    if (val < root->data)
    {
        root->l = insert(root->l, val);
    }
    else if (val > root->data)
    {
        root->r = insert(root->r, val);
    }
    else
    {
        return root; // no duplicates
    }

    // 2. update height of this ancestor
    root->height = 1 + max(height(root->l), height(root->r));

    // 3. get balance factor to check if this node became unbalanced
    int balance = getbalance(root);

    // 4. four cases

    // left left
    if (balance > 1 && val < root->l->data)
    {
        return rightrotate(root);
    }
    // right right
    if (balance < -1 && val > root->r->data)
    {
        return leftrotate(root);
    }
    // left right
    if (balance > 1 && val > root->l->data)
    {
        root->l = leftrotate(root->l);
        return rightrotate(root);
    }
    // right left
    if (balance < -1 && val < root->r->data)
    {
        root->r = rightrotate(root->r);
        return leftrotate(root);
    }

    return root;
}

struct avl *min(struct avl *n)
{
    while (n->l != NULL)
    {
        n = n->l;
    }
    return n;
}

struct avl *deletenode(struct avl *root, int key)
{
    if (root == NULL)
    {
        return root;
    }

    // 1. normal BST delete
    if (key < root->data)
    {
        root->l = deletenode(root->l, key);
    }
    else if (key > root->data)
    {
        root->r = deletenode(root->r, key);
    }
    else
    {
        if (root->l == NULL)
        {
            struct avl *temp = root->r;
            free(root);
            return temp;
        }
        else if (root->r == NULL)
        {
            struct avl *temp = root->l;
            free(root);
            return temp;
        }
        struct avl *temp = min(root->r);
        root->data = temp->data;
        root->r = deletenode(root->r, temp->data);
    }

    // 2. update height
    root->height = 1 + max(height(root->l), height(root->r));

    // 3. get balance factor
    int balance = getbalance(root);

    // 4. four cases (rebalance)

    // left left
    if (balance > 1 && getbalance(root->l) >= 0)
    {
        return rightrotate(root);
    }
    // left right
    if (balance > 1 && getbalance(root->l) < 0)
    {
        root->l = leftrotate(root->l);
        return rightrotate(root);
    }
    // right right
    if (balance < -1 && getbalance(root->r) <= 0)
    {
        return leftrotate(root);
    }
    // right left
    if (balance < -1 && getbalance(root->r) > 0)
    {
        root->r = rightrotate(root->r);
        return leftrotate(root);
    }

    return root;
}

void inorder(struct avl *root)
{
    if (root == NULL)
    {
        return;
    }
    inorder(root->l);
    cout << root->data << " ";
    inorder(root->r);
}

void preorder(struct avl *root)
{
    if (root == NULL)
    {
        return;
    }
    cout << root->data << " ";
    preorder(root->l);
    preorder(root->r);
}

int main()
{
    struct avl *root = NULL;
    int vals[] = {50, 30, 20, 40, 70, 60, 80, 10};

    for (int i = 0; i < 8; i++)
    {
        root = insert(root, vals[i]);
    }

    cout << "Inorder traversal: ";
    inorder(root);

    cout << "\nPreorder traversal (shows tree shape): ";
    preorder(root);

    cout << "\nRoot after balancing: " << root->data << " (height " << root->height << ")\n";

    cout << "Deleting 70\n";
    root = deletenode(root, 70);
    cout << "Inorder traversal after deletion: ";
    inorder(root);
    cout << "\nPreorder after deletion: ";
    preorder(root);
}

// AVL tree Normal

#include <stdlib.h>
#include <iostream>
using namespace std;

struct avl
{
    int data;
    int height;
    struct avl *l;
    struct avl *r;
};

int height(struct avl *n)
{
    if (n == NULL)
        return 0;
    return n->height;
}

int max(int a, int b)
{
    return (a > b) ? a : b;
}

struct avl *newnode(int val)
{
    struct avl *nn = (struct avl *)malloc(sizeof(struct avl));
    nn->data = val;
    nn->height = 1;
    nn->l = NULL;
    nn->r = NULL;
    return nn;
}

struct avl *rightrotate(struct avl *y)
{
    struct avl *x = y->l;
    struct avl *t2 = x->r;

    x->r = y;
    y->l = t2;

    y->height = 1 + max(height(y->l), height(y->r));
    x->height = 1 + max(height(x->l), height(x->r));

    return x;
}

struct avl *leftrotate(struct avl *x)
{
    struct avl *y = x->r;
    struct avl *t2 = y->l;

    y->l = x;
    x->r = t2;

    x->height = 1 + max(height(x->l), height(x->r));
    y->height = 1 + max(height(y->l), height(y->r));

    return y;
}

int balancefactor(struct avl *n)
{
    if (n == NULL)
        return 0;
    return height(n->l) - height(n->r);
}

struct avl *insert(struct avl *root, int val)
{
    if (root == NULL)
        return newnode(val);

    if (val < root->data)
        root->l = insert(root->l, val);
    else if (val > root->data)
        root->r = insert(root->r, val);
    else
        return root;

    root->height = 1 + max(height(root->l), height(root->r));

    int bf = balancefactor(root);

    if (bf > 1 && val < root->l->data)
        return rightrotate(root);

    if (bf < -1 && val > root->r->data)
        return leftrotate(root);

    if (bf > 1 && val > root->l->data)
    {
        root->l = leftrotate(root->l);
        return rightrotate(root);
    }

    if (bf < -1 && val < root->r->data)
    {
        root->r = rightrotate(root->r);
        return leftrotate(root);
    }

    return root;
}

struct avl *minnode(struct avl *n)
{
    while (n->l != NULL)
        n = n->l;
    return n;
}

struct avl *deletenode(struct avl *root, int key)
{
    if (root == NULL)
        return root;

    if (key < root->data)
        root->l = deletenode(root->l, key);
    else if (key > root->data)
        root->r = deletenode(root->r, key);
    else
    {
        if (root->l == NULL || root->r == NULL)
        {
            struct avl *temp = root->l ? root->l : root->r;

            if (temp == NULL)
            {
                free(root);
                return NULL;
            }
            else
            {
                *root = *temp;
                free(temp);
            }
        }
        else
        {
            struct avl *temp = minnode(root->r);
            root->data = temp->data;
            root->r = deletenode(root->r, temp->data);
        }
    }

    root->height = 1 + max(height(root->l), height(root->r));

    int bf = balancefactor(root);

    if (bf > 1 && balancefactor(root->l) >= 0)
        return rightrotate(root);

    if (bf > 1 && balancefactor(root->l) < 0)
    {
        root->l = leftrotate(root->l);
        return rightrotate(root);
    }

    if (bf < -1 && balancefactor(root->r) <= 0)
        return leftrotate(root);

    if (bf < -1 && balancefactor(root->r) > 0)
    {
        root->r = rightrotate(root->r);
        return leftrotate(root);
    }

    return root;
}

void inorder(struct avl *root)
{
    if (root == NULL)
        return;
    inorder(root->l);
    cout << root->data << " ";
    inorder(root->r);
}

int main()
{
    struct avl *root = NULL;

    root = insert(root, 10);
    root = insert(root, 20);
    root = insert(root, 30);
    root = insert(root, 40);
    root = insert(root, 50);
    root = insert(root, 25);

    cout << "Inorder traversal: ";
    inorder(root);

    cout << "\nDeleting 40\n";
    root = deletenode(root, 40);

    cout << "Inorder traversal after deletion: ";
    inorder(root);

    return 0;
}

// Hashing

// linear probing

#include <iostream>
using namespace std;
void linearProbing(int hashTable[], int size, int key)
{
    int hashIndex = key % size;
    while (hashTable[hashIndex] != -1)
    {
        hashIndex = (hashIndex + 1) % size;
    }
    hashTable[hashIndex] = key;
}
void display(int hashTable[], int size)
{
    for (int i = 0; i < size; i++)
    {
        if (hashTable[i] != -1)
        {
            cout << "Index: " << i << " Key: " << hashTable[i] << endl;
        }
    }
}
int main()
{
    int size = 10;
    int hashTable[10];
    for (int i = 0; i < size; i++)
    {
        hashTable[i] = -1;
    }
    linearProbing(hashTable, size, 1);
    linearProbing(hashTable, size, 11);
    linearProbing(hashTable, size, 21);
    display(hashTable, size);
}

// quadratic probing

#include <iostream>
using namespace std;
void quadraticProbing(int hashTable[], int size, int key)
{
    int hashIndex = key % size;
    int i = 0;
    while (hashTable[hashIndex] != -1)
    {
        i++;
        hashIndex = (key + i * i) % size;
    }
    hashTable[hashIndex] = key;
}
void display(int hashTable[], int size)
{
    for (int i = 0; i < size; i++)
    {
        if (hashTable[i] != -1)
        {
            cout << "Index: " << i << " Key: " << hashTable[i] << endl;
        }
    }
}
int main()
{
    int size = 10;
    int hashTable[10];
    for (int i = 0; i < size; i++)
    {
        hashTable[i] = -1;
    }
    quadraticProbing(hashTable, size, 1);
    quadraticProbing(hashTable, size, 11);
    quadraticProbing(hashTable, size, 21);
    display(hashTable, size);
}

// double hashing
#include <iostream>
using namespace std;
int hash1(int key, int size)
{
    return key % size;
}
int hash2(int key, int size)
{
    return 7 - (key % 7);
}
void doubleHashing(int hashTable[], int size, int key)
{
    int hashIndex = hash1(key, size);
    int stepSize = hash2(key, size);
    while (hashTable[hashIndex] != -1)
    {
        hashIndex = (hashIndex + stepSize) % size;
    }
    hashTable[hashIndex] = key;
}
void display(int hashTable[], int size)
{
    for (int i = 0; i < size; i++)
    {
        if (hashTable[i] != -1)
        {
            cout << "Index: " << i << " Key: " << hashTable[i] << endl;
        }
    }
}
int main()
{
    int size = 10;
    int hashTable[10];
    for (int i = 0; i < size; i++)
    {
        hashTable[i] = -1;
    }
    doubleHashing(hashTable, size, 1);
    doubleHashing(hashTable, size, 11);
    doubleHashing(hashTable, size, 21);
    display(hashTable, size);
}

// separate chaining
#include <iostream>
using namespace std;
struct Node
{
    int key;
    Node *next;
};
void insert(Node *hashTable[], int size, int key)
{
    int hashIndex = key % size;
    Node *newNode = new Node();
    newNode->key = key;
    newNode->next = hashTable[hashIndex];
    hashTable[hashIndex] = newNode;
}
void display(Node *hashTable[], int size)
{
    for (int i = 0; i < size; i++)
    {
        Node *temp = hashTable[i];
        if (temp != NULL)
        {
            cout << "Index: " << i << " Keys: ";
            while (temp != NULL)
            {
                cout << temp->key << " ";
                temp = temp->next;
            }
            cout << endl;
        }
    }
}
int main()
{
    int size = 10;
    Node *hashTable[10];
    for (int i = 0; i < size; i++)
    {
        hashTable[i] = NULL;
    }
    insert(hashTable, size, 1);
    insert(hashTable, size, 11);
    insert(hashTable, size, 21);
    display(hashTable, size);
}

// Graph Traversal (DFS & BFS)

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 20

struct graph
{
    int adj[MAX][MAX];
    int n;
};

void initgraph(struct graph *g, int n)
{
    g->n = n;

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            g->adj[i][j] = 0;
}

void addedgeundirected(struct graph *g, int u, int v)
{
    g->adj[u][v] = 1;
    g->adj[v][u] = 1;
}

void addedgedirected(struct graph *g, int u, int v)
{
    g->adj[u][v] = 1;
}

void dfsutil(struct graph *g, int v, int visited[])
{
    visited[v] = 1;
    cout << v << " ";

    for (int i = 0; i < g->n; i++)
    {
        if (g->adj[v][i] && !visited[i])
            dfsutil(g, i, visited);
    }
}

void dfs(struct graph *g, int start)
{
    int visited[MAX] = {0};
    dfsutil(g, start, visited);
}

void bfs(struct graph *g, int start)
{
    int visited[MAX] = {0};
    int queue[MAX];
    int front = 0, rear = 0;

    visited[start] = 1;
    queue[rear++] = start;

    while (front < rear)
    {
        int v = queue[front++];
        cout << v << " ";

        for (int i = 0; i < g->n; i++)
        {
            if (g->adj[v][i] && !visited[i])
            {
                visited[i] = 1;
                queue[rear++] = i;
            }
        }
    }
}

void display(struct graph *g)
{
    cout << "\nAdjacency matrix:\n";

    for (int i = 0; i < g->n; i++)
    {
        for (int j = 0; j < g->n; j++)
            cout << g->adj[i][j] << " ";
        cout << endl;
    }
}

int main()
{
    struct graph g;

    initgraph(&g, 5);

    addedgeundirected(&g, 0, 1);
    addedgeundirected(&g, 0, 2);
    addedgeundirected(&g, 1, 3);
    addedgeundirected(&g, 2, 4);

    display(&g);

    cout << "\nDFS: ";
    dfs(&g, 0);

    cout << "\nBFS: ";
    bfs(&g, 0);

    struct graph directed;
    initgraph(&directed, 5);

    addedgedirected(&directed, 0, 1);
    addedgedirected(&directed, 0, 2);
    addedgedirected(&directed, 1, 3);
    addedgedirected(&directed, 3, 4);

    cout << "\n\nDirected graph:";
    display(&directed);

    return 0;
}

// weighted graph and unweighted graph

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 20
#define INF 99999

struct graph
{
    int adj[MAX][MAX];
    int n;
    int directed;
    int weighted;
};

void initgraph(struct graph *g, int n, int directed, int weighted)
{
    g->n = n;
    g->directed = directed;
    g->weighted = weighted;

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            g->adj[i][j] = (i == j) ? 0 : INF;
}

void addedge(struct graph *g, int u, int v, int w)
{
    if (!g->weighted)
        w = 1;

    g->adj[u][v] = w;

    if (!g->directed)
        g->adj[v][u] = w;
}

void display(struct graph *g)
{
    for (int i = 0; i < g->n; i++)
    {
        for (int j = 0; j < g->n; j++)
        {
            if (g->adj[i][j] == INF)
                cout << "INF ";
            else
                cout << g->adj[i][j] << " ";
        }
        cout << endl;
    }
}

int main()
{
    struct graph unweighted;
    initgraph(&unweighted, 5, 0, 0);

    addedge(&unweighted, 0, 1, 0);
    addedge(&unweighted, 0, 2, 0);
    addedge(&unweighted, 1, 3, 0);
    addedge(&unweighted, 2, 4, 0);

    cout << "Undirected unweighted graph:\n";
    display(&unweighted);

    struct graph weighted;
    initgraph(&weighted, 5, 0, 1);

    addedge(&weighted, 0, 1, 10);
    addedge(&weighted, 0, 2, 5);
    addedge(&weighted, 1, 3, 3);
    addedge(&weighted, 2, 3, 2);
    addedge(&weighted, 3, 4, 4);

    cout << "\nUndirected weighted graph:\n";
    display(&weighted);

    return 0;
}

// single source shortest path algorithms

//  Dijkstra's algorithm = Dijkstra’s algorithm is a popular method used to find the shortest path between nodes in a graph,
//  which can represent things like road networks or computer networks.
// eg.if d[u] + c(u, v) < d[v]: d[v] = d[u] + c(u, v)

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 20
#define INF 99999

int mindistance(int dist[], int visited[], int n)
{
    int min = INF;
    int index = -1;

    for (int i = 0; i < n; i++)
    {
        if (!visited[i] && dist[i] < min)
        {
            min = dist[i];
            index = i;
        }
    }

    return index;
}

void dijkstra(int graph[MAX][MAX], int n, int src)
{
    int dist[MAX];
    int visited[MAX] = {0};

    for (int i = 0; i < n; i++)
        dist[i] = INF;

    dist[src] = 0;

    for (int count = 0; count < n - 1; count++)
    {
        int u = mindistance(dist, visited, n);

        if (u == -1)
            break;

        visited[u] = 1;

        for (int v = 0; v < n; v++)
        {
            if (!visited[v] &&
                graph[u][v] != INF &&
                dist[u] != INF &&
                dist[u] + graph[u][v] < dist[v])
            {
                dist[v] = dist[u] + graph[u][v];
            }
        }
    }

    cout << "Shortest distances from " << src << ":\n";

    for (int i = 0; i < n; i++)
        cout << src << " -> " << i << " = " << dist[i] << endl;
}

int main()
{
    int graph[MAX][MAX] = {
        {0, 10, 5, INF, INF},
        {10, 0, 2, 1, INF},
        {5, 2, 0, 9, 2},
        {INF, 1, 9, 0, 4},
        {INF, INF, 2, 4, 0}};

    dijkstra(graph, 5, 0);

    return 0;
}

// Bellman-Ford algorithm : The Bellman-Ford algorithm is a method used to find the shortest path ,
// from a starting point (or node) to all other points in a graph.

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAXV 20
#define MAXE 50
#define INF 99999

struct edge
{
    int u;
    int v;
    int w;
};

void bellmanford(struct edge edges[], int V, int E, int src)
{
    int dist[MAXV];

    for (int i = 0; i < V; i++)
        dist[i] = INF;

    dist[src] = 0;

    for (int i = 1; i <= V - 1; i++)
    {
        for (int j = 0; j < E; j++)
        {
            int u = edges[j].u;
            int v = edges[j].v;
            int w = edges[j].w;

            if (dist[u] != INF && dist[u] + w < dist[v])
                dist[v] = dist[u] + w;
        }
    }

    for (int i = 0; i < E; i++)
    {
        int u = edges[i].u;
        int v = edges[i].v;
        int w = edges[i].w;

        if (dist[u] != INF && dist[u] + w < dist[v])
        {
            cout << "Negative weight cycle exists\n";
            return;
        }
    }

    cout << "Shortest distances from " << src << ":\n";

    for (int i = 0; i < V; i++)
        cout << src << " -> " << i << " = " << dist[i] << endl;
}

int main()
{
    struct edge edges[MAXE] = {
        {0, 1, 6},
        {0, 2, 7},
        {1, 2, 8},
        {1, 3, 5},
        {1, 4, -4},
        {2, 3, -3},
        {2, 4, 9},
        {3, 1, -2},
        {4, 3, 7}};

    bellmanford(edges, 5, 9, 0);

    return 0;
}

// Floyd-Warshall algorithm

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 20
#define INF 99999

void floydwarshall(int dist[MAX][MAX], int n)
{
    for (int k = 0; k < n; k++)
    {
        for (int i = 0; i < n; i++)
        {
            for (int j = 0; j < n; j++)
            {
                if (dist[i][k] != INF &&
                    dist[k][j] != INF &&
                    dist[i][k] + dist[k][j] < dist[i][j])
                {
                    dist[i][j] = dist[i][k] + dist[k][j];
                }
            }
        }
    }

    cout << "All-pairs shortest path matrix:\n";

    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++)
        {
            if (dist[i][j] == INF)
                cout << "INF ";
            else
                cout << dist[i][j] << " ";
        }
        cout << endl;
    }
}

int main()
{
    int dist[MAX][MAX] = {
        {0, 5, INF, 10},
        {INF, 0, 3, INF},
        {INF, INF, 0, 1},
        {INF, INF, INF, 0}};

    floydwarshall(dist, 4);

    return 0;
}

// prims and kruskal's algorithm = minimum spanning tree algorithms used to find the minimum spanning tree of a weighted undirected graph.
// A minimum spanning tree of an undirected graph G(V,E) is a tree formed from graph edges that connects all the vertices of G at lowest total cost.

// Kruskal's algorithm = Kruskal's algorithm is a greedy algorithm used to find the minimum spanning tree of a weighted undirected graph.
//  It works by sorting all the edges in non-decreasing order of their weight and adding them
//  to the spanning tree if they do not form a cycle with the already included edges.
// The process continues until there are (V-1) edges in the spanning tree, where V is the number of vertices in the graph.

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 50

struct edge
{
    int u;
    int v;
    int w;
};

int parent[MAX];
int rankvalue[MAX];

int find(int x)
{
    if (parent[x] != x)
        parent[x] = find(parent[x]);

    return parent[x];
}

void unionset(int a, int b)
{
    int ra = find(a);
    int rb = find(b);

    if (ra == rb)
        return;

    if (rankvalue[ra] < rankvalue[rb])
        parent[ra] = rb;
    else if (rankvalue[ra] > rankvalue[rb])
        parent[rb] = ra;
    else
    {
        parent[rb] = ra;
        rankvalue[ra]++;
    }
}

void sortedges(struct edge edges[], int E)
{
    for (int i = 0; i < E - 1; i++)
    {
        for (int j = 0; j < E - i - 1; j++)
        {
            if (edges[j].w > edges[j + 1].w)
            {
                struct edge temp = edges[j];
                edges[j] = edges[j + 1];
                edges[j + 1] = temp;
            }
        }
    }
}

void kruskal(struct edge edges[], int V, int E)
{
    for (int i = 0; i < V; i++)
    {
        parent[i] = i;
        rankvalue[i] = 0;
    }

    sortedges(edges, E);

    int count = 0;
    int total = 0;

    cout << "Edges in MST:\n";

    for (int i = 0; i < E && count < V - 1; i++)
    {
        if (find(edges[i].u) != find(edges[i].v))
        {
            cout << edges[i].u << " - "
                 << edges[i].v << " : "
                 << edges[i].w << endl;

            total += edges[i].w;
            unionset(edges[i].u, edges[i].v);
            count++;
        }
    }

    cout << "Minimum cost = " << total << endl;
}

int main()
{
    struct edge edges[MAX] = {
        {0, 1, 10},
        {0, 2, 6},
        {0, 3, 5},
        {1, 3, 15},
        {2, 3, 4}};

    kruskal(edges, 4, 5);

    return 0;
}

// prims algorithm = Prim's algorithm is a greedy algorithm used to find the minimum spanning tree of a weighted undirected graph.
//  It starts with an arbitrary vertex and grows the spanning tree by adding the cheapest edge from the
//  tree to a vertex outside the tree until all vertices are included.

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 20
#define INF 99999

int minkey(int key[], int used[], int n)
{
    int min = INF;
    int index = -1;

    for (int i = 0; i < n; i++)
    {
        if (!used[i] && key[i] < min)
        {
            min = key[i];
            index = i;
        }
    }

    return index;
}

void prim(int graph[MAX][MAX], int n)
{
    int parent[MAX];
    int key[MAX];
    int used[MAX] = {0};

    for (int i = 0; i < n; i++)
    {
        key[i] = INF;
        parent[i] = -1;
    }

    key[0] = 0;

    for (int count = 0; count < n - 1; count++)
    {
        int u = minkey(key, used, n);

        if (u == -1)
            return;

        used[u] = 1;

        for (int v = 0; v < n; v++)
        {
            if (!used[v] &&
                graph[u][v] != INF &&
                graph[u][v] < key[v])
            {
                parent[v] = u;
                key[v] = graph[u][v];
            }
        }
    }

    int total = 0;

    cout << "Edges in MST:\n";

    for (int i = 1; i < n; i++)
    {
        cout << parent[i] << " - "
             << i << " : "
             << graph[i][parent[i]] << endl;

        total += graph[i][parent[i]];
    }

    cout << "Minimum cost = " << total << endl;
}

int main()
{
    int graph[MAX][MAX] = {
        {0, 2, 6, 6},
        {2, 0, 3, 8},
        {6, 3, 0, 5},
        {6, 8, 5, 0}};

    prim(graph, 4);

    return 0;
}

// matrix chain multiplication

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 20
#define INF 99999

void matrixchain(int p[], int n)
{
    int m[MAX][MAX];

    for (int i = 1; i <= n; i++)
        m[i][i] = 0;

    for (int length = 2; length <= n; length++)
    {
        for (int i = 1; i <= n - length + 1; i++)
        {
            int j = i + length - 1;
            m[i][j] = INF;

            for (int k = i; k < j; k++)
            {
                int cost = m[i][k] +
                           m[k + 1][j] +
                           p[i - 1] * p[k] * p[j];

                if (cost < m[i][j])
                    m[i][j] = cost;
            }
        }
    }

    cout << "Minimum number of multiplications = "
         << m[1][n] << endl;
}

int main()
{
    int p[] = {40, 20, 30, 10, 30};
    int n = 4;

    matrixchain(p, n);

    return 0;
}

// knapsack problem

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 50

int max(int a, int b)
{
    return (a > b) ? a : b;
}

int knapsack(int weight[], int value[], int n, int W)
{
    int dp[MAX][MAX];

    for (int i = 0; i <= n; i++)
    {
        for (int w = 0; w <= W; w++)
        {
            if (i == 0 || w == 0)
                dp[i][w] = 0;
            else if (weight[i - 1] <= w)
            {
                dp[i][w] = max(
                    value[i - 1] + dp[i - 1][w - weight[i - 1]],
                    dp[i - 1][w]);
            }
            else
                dp[i][w] = dp[i - 1][w];
        }
    }

    return dp[n][W];
}

int main()
{
    int weight[] = {10, 20, 30};
    int value[] = {60, 100, 120};

    int n = 3;
    int W = 50;

    cout << "Maximum value = "
         << knapsack(weight, value, n, W);

    return 0;
}

// Greedy algorithm == A greedy algorithm is a problem-solving approach that makes the
// best possible choice at each step to achieve a solution.
// The idea is to choose the option that looks best at the moment,
// without worrying about the overall problem

#include <stdlib.h>
#include <iostream>
using namespace std;

#define MAX 50

struct activity
{
    int start;
    int finish;
};

void sortactivities(struct activity a[], int n)
{
    for (int i = 0; i < n - 1; i++)
    {
        for (int j = 0; j < n - i - 1; j++)
        {
            if (a[j].finish > a[j + 1].finish)
            {
                struct activity temp = a[j];
                a[j] = a[j + 1];
                a[j + 1] = temp;
            }
        }
    }
}

void activityselection(struct activity a[], int n)
{
    sortactivities(a, n);

    int lastfinish = -1;

    cout << "Selected activities:\n";

    for (int i = 0; i < n; i++)
    {
        if (a[i].start >= lastfinish)
        {
            cout << "(" << a[i].start
                 << ", " << a[i].finish << ") ";

            lastfinish = a[i].finish;
        }
    }
}

int main()
{
    struct activity a[MAX] = {
        {1, 2},
        {3, 4},
        {0, 6},
        {5, 7},
        {8, 9},
        {5, 9}};

    activityselection(a, 6);

    return 0;
}

// huffman coding = Huffman Coding is a method of data compression that assigns variable-length codes to input characters,
//  with shorter codes assigned to more frequent characters.
//  The goal is to minimize the total length of the encoded message.

// Suppose we have a string: "BCAADDDCCACACAC" and need to compress it.
//  Character Frequency
//  A: 5
//  B: 1
//  C: 5
//  D: 3
//  We build a binary tree based on the frequencies and assign codes:
//  A: 0 (5 occurrences)
//  C: 10 (5 occurrences)
//  D: 110 (3 occurrences)
//  B: 111 (1 occurrence)
//  The encoded string would be: "1110100001101101011011001010"

#include <stdlib.h>
#include <iostream>
using namespace std;

struct huffman
{
    char data;
    int freq;
    struct huffman *l;
    struct huffman *r;
};

struct huffman *newnode(char data, int freq)
{
    struct huffman *nn =
        (struct huffman *)malloc(sizeof(struct huffman));

    nn->data = data;
    nn->freq = freq;
    nn->l = NULL;
    nn->r = NULL;

    return nn;
}

void swapnodes(struct huffman *a, struct huffman *b)
{
    struct huffman temp = *a;
    *a = *b;
    *b = temp;
}

void sortnodes(struct huffman *arr[], int n)
{
    for (int i = 0; i < n - 1; i++)
    {
        for (int j = 0; j < n - i - 1; j++)
        {
            if (arr[j]->freq > arr[j + 1]->freq)
            {
                struct huffman *temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
            }
        }
    }
}

void printcodes(struct huffman *root, int code[], int top)
{
    if (root->l != NULL)
    {
        code[top] = 0;
        printcodes(root->l, code, top + 1);
    }

    if (root->r != NULL)
    {
        code[top] = 1;
        printcodes(root->r, code, top + 1);
    }

    if (root->l == NULL && root->r == NULL)
    {
        cout << root->data << " : ";

        for (int i = 0; i < top; i++)
            cout << code[i];

        cout << endl;
    }
}

void huffman(char data[], int freq[], int n)
{
    struct huffman *arr[50];

    for (int i = 0; i < n; i++)
        arr[i] = newnode(data[i], freq[i]);

    int size = n;

    while (size > 1)
    {
        sortnodes(arr, size);

        struct huffman *left = arr[0];
        struct huffman *right = arr[1];

        struct huffman *parent =
            newnode('$', left->freq + right->freq);

        parent->l = left;
        parent->r = right;

        arr[0] = parent;

        for (int i = 1; i < size - 1; i++)
            arr[i] = arr[i + 1];

        size--;
    }

    int code[50];

    cout << "Huffman codes:\n";
    printcodes(arr[0], code, 0);
}

int main()
{
    char data[] = {'a', 'b', 'c', 'd', 'e', 'f'};
    int freq[] = {5, 9, 12, 13, 16, 45};

    huffman(data, freq, 6);

    return 0;
}

// N-Queens problem

#include <stdlib.h>
#include <iostream>
using namespace std;

#define N 4

int board[N][N];

int issafe(int row, int col)
{
    for (int i = 0; i < col; i++)
        if (board[row][i])
            return 0;

    for (int i = row, j = col; i >= 0 && j >= 0; i--, j--)
        if (board[i][j])
            return 0;

    for (int i = row, j = col; i < N && j >= 0; i++, j--)
        if (board[i][j])
            return 0;

    return 1;
}

int solve(int col)
{
    if (col >= N)
        return 1;

    for (int i = 0; i < N; i++)
    {
        if (issafe(i, col))
        {
            board[i][col] = 1;

            if (solve(col + 1))
                return 1;

            board[i][col] = 0;
        }
    }

    return 0;
}

void printboard()
{
    for (int i = 0; i < N; i++)
    {
        for (int j = 0; j < N; j++)
            cout << board[i][j] << " ";

        cout << endl;
    }
}

int main()
{
    if (solve(0))
        printboard();
    else
        cout << "No solution";

    return 0;
}

// Rat in a Maze problem

#include <stdlib.h>
#include <iostream>
using namespace std;

#define N 4

int maze[N][N] = {
    {1, 0, 0, 0},
    {1, 1, 0, 1},
    {0, 1, 0, 0},
    {1, 1, 1, 1}};

int solution[N][N] = {0};

int issafe(int x, int y)
{
    return x >= 0 && x < N &&
           y >= 0 && y < N &&
           maze[x][y] == 1 &&
           solution[x][y] == 0;
}

int solve(int x, int y)
{
    if (x == N - 1 && y == N - 1)
    {
        solution[x][y] = 1;
        return 1;
    }

    if (!issafe(x, y))
        return 0;

    solution[x][y] = 1;

    if (solve(x + 1, y))
        return 1;

    if (solve(x, y + 1))
        return 1;

    if (solve(x - 1, y))
        return 1;

    if (solve(x, y - 1))
        return 1;

    solution[x][y] = 0;

    return 0;
}

void printsolution()
{
    for (int i = 0; i < N; i++)
    {
        for (int j = 0; j < N; j++)
            cout << solution[i][j] << " ";

        cout << endl;
    }
}

int main()
{
    if (solve(0, 0))
        printsolution();
    else
        cout << "No path exists";

    return 0;
}
