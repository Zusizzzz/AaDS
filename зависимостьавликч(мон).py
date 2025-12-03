import random
import matplotlib.pyplot as plt
import math

#АВЛ дерево#

class AVLNode:
    """Узел AVL-дерева."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 0 

def get_height(node):
    if node is None:
        return -1
    return node.height

def get_balance(node):
    if node is None:
        return 0
    return get_height(node.right) - get_height(node.left)

def rotate_right(z):
    y = z.left
    T3 = y.right
    y.right = z
    z.left = T3
    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    return y

def rotate_left(z):
    y = z.right
    T2 = y.left
    y.left = z
    z.right = T2
    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    return y

def insert_avl(root, key):
    """Вставляет новый ключ и балансирует AVL-дерево."""
    if root is None:
        return AVLNode(key)
    
    if key < root.key:
        root.left = insert_avl(root.left, key)
    elif key > root.key:
        root.right = insert_avl(root.right, key)
    else:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))
    balance = get_balance(root)
    
    if balance < -1:
        if key < root.left.key:
            return rotate_right(root)
        else:
            root.left = rotate_left(root.left)
            return rotate_right(root)
    
    if balance > 1:
        if key > root.right.key:
            return rotate_left(root)
        else:
            root.right = rotate_right(root.right)
            return rotate_left(root)

    return root

#Красно-черное дерево#

RED = True
BLACK = False

NIL_LEAF = type('NIL_LEAF', (object,), {
    'color': BLACK,
    'left': None,
    'right': None,
    'parent': None,
    'key': None,
})()

class RBNode:
    def __init__(self, key):
        self.key = key
        self.color = RED
        self.left = NIL_LEAF
        self.right = NIL_LEAF
        self.parent = NIL_LEAF

class RBTree:
    def __init__(self):
        self.root = NIL_LEAF

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        if y.left != NIL_LEAF: y.left.parent = x
        y.parent = x.parent
        if x.parent == NIL_LEAF: self.root = y
        elif x == x.parent.left: x.parent.left = y
        else: x.parent.right = y
        y.left = x
        x.parent = y

    def _rotate_right(self, x):
        y = x.left
        x.left = y.right
        if y.right != NIL_LEAF: y.right.parent = x
        y.parent = x.parent
        if x.parent == NIL_LEAF: self.root = y
        elif x == x.parent.right: x.parent.right = y
        else: x.parent.left = y
        y.right = x
        x.parent = y

    def _fix_insert(self, k):
        while k.parent.color == RED:
            if k.parent == k.parent.parent.right:
                uncle = k.parent.parent.left
                if uncle.color == RED:
                    uncle.color = BLACK
                    k.parent.color = BLACK
                    k.parent.parent.color = RED
                    k = k.parent.parent
                else:
                    if k == k.parent.left:
                        k = k.parent
                        self._rotate_right(k)
                    k.parent.color = BLACK
                    k.parent.parent.color = RED
                    self._rotate_left(k.parent.parent)
            else:
                uncle = k.parent.parent.right
                if uncle.color == RED:
                    uncle.color = BLACK
                    k.parent.color = BLACK
                    k.parent.parent.color = RED
                    k = k.parent.parent
                else:
                    if k == k.parent.right:
                        k = k.parent
                        self._rotate_left(k)
                    k.parent.color = BLACK
                    k.parent.parent.color = RED
                    self._rotate_right(k.parent.parent)
            
            if k == self.root: break
        
        self.root.color = BLACK

    def insert_rbt(self, key):
        node = RBNode(key)
        
        current = self.root
        parent = NIL_LEAF
        
        while current != NIL_LEAF:
            parent = current
            if node.key < current.key: current = current.left
            elif node.key > current.key: current = current.right
            else: return 
        
        node.parent = parent
        if parent == NIL_LEAF: self.root = node
        elif node.key < parent.key: parent.left = node
        else: parent.right = node

        if node.parent == NIL_LEAF: 
            node.color = BLACK
            return
        if node.parent.parent == NIL_LEAF: return

        self._fix_insert(node)

def calculate_rbt_height(rbt_instance):
    if rbt_instance.root == NIL_LEAF:
        return -1

    def get_height_recursive(node):
        if node == NIL_LEAF:
            return -1
        
        return 1 + max(get_height_recursive(node.left), get_height_recursive(node.right))
            
    return get_height_recursive(rbt_instance.root)


#Эксперимент#

N_min = 1000
N_max = 10000
N_step = 100
N_values = list(range(N_min, N_max + N_step, N_step))

avl_heights = []
rbt_heights = []

print(f"Запуск эксперимента AVL и RBT со случайными ключами: N от {N_min} до {N_max}, шаг {N_step}.")

for n in N_values:
    
    keys = list(range(1, n + 1)) 
    random.shuffle(keys) 
    
    # --- AVL-дерево ---
    avl_root = None
    for key in keys:
        avl_root = insert_avl(avl_root, key)
    
    avl_heights.append(get_height(avl_root))
    
    # --- Красно-Черное дерево (RBT) ---
    rbt = RBTree()
    for key in keys:
        rbt.insert_rbt(key) 
    rbt_heights.append(calculate_rbt_height(rbt))
    
    if n % 2000 == 0:
        print(f"Прогресс: N = {n}")

#Отрисовка графиков#

# 5. Нижняя оценка (Идеальное дерево)
log2_values = [math.log2(n) for n in N_values]

# 1. Верхняя оценка AVL
AVL_CONSTANT = 1.44
AVL_OFFSET = -1.33 
avl_max_values = [AVL_CONSTANT * math.log2(n) + AVL_OFFSET for n in N_values]

# 2. Верхняя оценка RBT
RBT_CONSTANT = 2.0
rbt_max_values = [RBT_CONSTANT * math.log2(n + 1) for n in N_values]

plt.figure(figsize=(12, 7))

# 4. Экспериментальная высота RBT
plt.plot(N_values, rbt_heights, 
          label='Экспериментальная высота RBT', 
          color='orange', 
          linewidth=2.5) 

# 3. Экспериментальная высота AVL
plt.plot(N_values, avl_heights, 
          label='Экспериментальная высота AVL', 
          color='green', 
          linewidth=2.5)

# 5. Нижняя оценка (Лучший случай)
plt.plot(N_values, log2_values, 
          label=r'$h_{\min}(n) = \log_2(n)$ (Нижняя/Лучшая оценка)', 
          color='blue', 
          linestyle='--', 
          linewidth=1.5)

# 2. Верхняя оценка RBT (Худший случай RBT)
plt.plot(N_values, rbt_max_values, 
          label=r'$h_{\max\_RBT}(n) = 2 \cdot \log_2(n+1)$ (Верхняя оценка RBT)', 
          color='purple', 
          linestyle=':', 
          linewidth=1.5) 

# 1. Верхняя оценка AVL (Худший случай AVL)
plt.plot(N_values, avl_max_values, 
          label=r'$h_{\max\_AVL}(n) = 1.44 \cdot \log_2(n) - 1.33$ (Верхняя оценка AVL)', 
          color='red', 
          linestyle='-.', 
          linewidth=1.5)

plt.title('Сравнение высоты AVL и КЧ деревьев на случайных ключах')
plt.xlabel('N (количество ключей)')
plt.ylabel('Высота дерева (h)')
plt.grid(True, linestyle=':')
plt.legend()
plt.show()
