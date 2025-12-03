import random
import matplotlib.pyplot as plt
import math

#BST-дерево#

class BSTNode:
    """Узел BST-дерева."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def insert_bst(root, key):
    if root is None:
        return BSTNode(key)
    
    if key < root.key:
        root.left = insert_bst(root.left, key)
    elif key > root.key:
        root.right = insert_bst(root.right, key)
    
    return root

def calculate_bst_height(root):
    if root is None:
        return -1
    
    return 1 + max(calculate_bst_height(root.left), calculate_bst_height(root.right))

#Эксперимент#

N_min = 1000
N_max = 10000
N_step = 100
N_values = list(range(N_min, N_max + N_step, N_step))

bst_heights = []

print(f"Запуск эксперимента BST: N от {N_min} до {N_max}, шаг {N_step}.")

for n in N_values:
    
    keys = list(range(1, n + 1)) 
    random.shuffle(keys)
    
    # BST-дерево
    bst_root = None
    for key in keys:
        bst_root = insert_bst(bst_root, key)
    
    # Высота BST для данного случайного набора
    bst_heights.append(calculate_bst_height(bst_root))
    
    if n % 2000 == 0:
        print(f"Прогресс: N = {n}")

#Отрисовка графиков#

# 1. Асимптотика
log2_values = [math.log2(n) for n in N_values]


# Экспериментальная высота BST
plt.plot(N_values, bst_heights, 
          label='Экспериментальная высота BST (M=1, Случайный ввод)', 
          color='orange', 
          linewidth=2.5, 
          linestyle='-')


# Асимптотика
plt.plot(N_values, log2_values, 
          label=r'$h_{\min}(n) = \log_2(n)$ (Лучшая/Нижняя оценка)', 
          color='blue', 
          linestyle=':', 
          linewidth=1.5)

plt.title('Сравнение высоты BST с асимптотикой')
plt.xlabel('N (количество ключей)')
plt.ylabel('Высота дерева (h)')
plt.grid(True, linestyle=':')
plt.legend()
plt.show()
