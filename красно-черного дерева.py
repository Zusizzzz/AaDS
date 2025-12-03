from collections import deque
import math

# Константы для цветов
RED = True
BLACK = False

class Node:
    """
    Класс, представляющий узел Красно-черного дерева.
    """
    def __init__(self, key, color=RED, parent=None, nil_node=None):
        self.key = key
        self.color = color
        self.parent = parent
        
        # Инициализируем потомков как NIL-узлы
        # nil_node - это ссылка на один и тот же центральный объект NIL
        self.left = nil_node
        self.right = nil_node

class RedBlackTree:
    """
    Класс, реализующий Красно-черное дерево (RBT) с операциями вставки и удаления.
    """
    def __init__(self):
        # NIL-узел: все внешние узлы и пустоты - это черный NIL-узел
        self.NIL = Node(key=None, color=BLACK)
        self.NIL.left = self.NIL.right = self.NIL.parent = self.NIL
        self.root = self.NIL # Корень изначально является NIL

    # --- УТИЛИТЫ ---
    
    def _is_red(self, node):
        return node is not self.NIL and node.color == RED
    
    def _is_black(self, node):
        return node is self.NIL or node.color == BLACK
    
    # --- ОПЕРАЦИИ ВРАЩЕНИЯ ---
    
    def _rotate_left(self, x):
        """Левое вращение вокруг узла x."""
        y = x.right
        x.right = y.left
        
        if y.left != self.NIL:
            y.left.parent = x
            
        y.parent = x.parent
        
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
            
        y.left = x
        x.parent = y
        
    def _rotate_right(self, y):
        """Правое вращение вокруг узла y."""
        x = y.left
        y.left = x.right
        
        if x.right != self.NIL:
            x.right.parent = y
            
        x.parent = y.parent
        
        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
            
        x.right = y
        y.parent = x

    # --- ВСТАВКА (INSERT) ---

    def insert(self, key):
        """Публичный метод для вставки нового ключа в дерево."""
        new_node = Node(key, color=RED, parent=self.NIL, nil_node=self.NIL)
        current = self.root
        parent = self.NIL
        
        # 1. Стандартная вставка BST
        while current != self.NIL:
            parent = current
            if new_node.key <= current.key: # Дубликаты идут влево
                current = current.left
            else:
                current = current.right

        new_node.parent = parent
        
        if parent == self.NIL:
            self.root = new_node
        elif new_node.key <= parent.key:
            parent.left = new_node
        else:
            parent.right = new_node
            
        # 2. Восстановление свойств RBT
        self._fix_insert(new_node)
        
    def _fix_insert(self, k):
        """Восстанавливает свойства RBT после вставки узла k."""
        # Пока узел красный и его родитель тоже красный (нарушение Свойства 4)
        while self._is_red(k) and self._is_red(k.parent):
            # Определяем дедушку. Если родитель - корень, то grandparent - NIL (черный) и цикл прервется.
            # Если k.parent.parent == self.NIL, цикл прерывается, т.к. NIL черный.
            # Нам нужно убедиться, что k.parent.parent не NIL, если мы собираемся получить дядю.
            if k.parent.parent == self.NIL:
                break
                
            grandparent = k.parent.parent
            
            # Если родитель находится слева
            if k.parent == grandparent.left:
                uncle = grandparent.right
                
                # Случай 1: Дядя красный (Перекрашивание)
                if self._is_red(uncle):
                    k.parent.color = BLACK
                    uncle.color = BLACK
                    grandparent.color = RED
                    k = grandparent # Поднимаемся на два уровня
                    
                else:
                    # Случай 2: Дядя черный, k - правый потомок (LR-случай)
                    if k == k.parent.right:
                        k = k.parent
                        self._rotate_left(k)
                        
                    # Случай 3: Дядя черный, k - левый потомок (LL-случай)
                    k.parent.color = BLACK
                    grandparent.color = RED
                    self._rotate_right(grandparent)
            
            # Если родитель находится справа (симметричные случаи)
            else:
                uncle = grandparent.left
                
                # Случай 1: Дядя красный (Перекрашивание)
                if self._is_red(uncle):
                    k.parent.color = BLACK
                    uncle.color = BLACK
                    grandparent.color = RED
                    k = grandparent
                    
                else:
                    # Случай 2: Дядя черный, k - левый потомок (RL-случай)
                    if k == k.parent.left:
                        k = k.parent
                        self._rotate_right(k)
                        
                    # Случай 3: Дядя черный, k - правый потомок (RR-случай)
                    k.parent.color = BLACK
                    grandparent.color = RED
                    self._rotate_left(grandparent)

        # Свойство 2: Корень всегда черный
        self.root.color = BLACK
        
    # --- УДАЛЕНИЕ (DELETE) ---

    def _find_min_node(self, node):
        """Находит минимальный узел в поддереве."""
        current = node
        while current != self.NIL and current.left != self.NIL:
            current = current.left
        return current

    def _transplant(self, u, v):
        """Заменяет поддерево в корне u поддеревом в корне v."""
        if u.parent == self.NIL:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def delete(self, key):
        """Публичный метод для удаления ключа из дерева."""
        z = self._search_node(self.root, key)
        if z == self.NIL:
            print(f"Ключ {key} не найден.")
            return

        y = z
        y_original_color = y.color
        
        if z.left == self.NIL:
            x = z.right
            self._transplant(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._find_min_node(z.right) # y - преемник
            y_original_color = y.color
            x = y.right
            
            if y.parent == z:
                # x - это NIL или правый потомок y. Его родитель должен быть y.
                x.parent = y 
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
                
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        
        if y_original_color == BLACK:
            self._fix_delete(x)

    def _fix_delete(self, x):
        """Восстанавливает свойства RBT после удаления черного узла."""
        while x != self.root and self._is_black(x):
            if x == x.parent.left:
                w = x.parent.right # w - родной брат (sibling)
                
                # Случай 1: Брат w красный
                if self._is_red(w):
                    w.color = BLACK
                    x.parent.color = RED
                    self._rotate_left(x.parent)
                    w = x.parent.right
                    
                # Случай 2: Брат w черный, оба его потомка черные
                if self._is_black(w.left) and self._is_black(w.right):
                    w.color = RED
                    x = x.parent
                else:
                    # Случай 3: Брат w черный, w.right черный, w.left красный (превращаем в Случай 4)
                    if self._is_black(w.right):
                        w.left.color = BLACK
                        w.color = RED
                        self._rotate_right(w)
                        w = x.parent.right # Обновляем w
                        
                    # Случай 4: Брат w черный, w.right красный (завершающий случай)
                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.right.color = BLACK
                    self._rotate_left(x.parent)
                    x = self.root # Завершаем цикл
                    
            else: # Симметричные случаи (x - правый потомок)
                w = x.parent.left
                
                # Случай 1
                if self._is_red(w):
                    w.color = BLACK
                    x.parent.color = RED
                    self._rotate_right(x.parent)
                    w = x.parent.left
                    
                # Случай 2
                if self._is_black(w.right) and self._is_black(w.left):
                    w.color = RED
                    x = x.parent
                else:
                    # Случай 3
                    if self._is_black(w.left):
                        w.right.color = BLACK
                        w.color = RED
                        self._rotate_left(w)
                        w = x.parent.left
                        
                    # Случай 4
                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.left.color = BLACK
                    self._rotate_right(x.parent)
                    x = self.root
                    
        x.color = BLACK

    def _search_node(self, node, key):
        """Находит узел с заданным ключом."""
        if node == self.NIL or node.key == key:
            return node
        
        if key < node.key:
            return self._search_node(node.left, key)
        return self._search_node(node.right, key)

    # --- ПЕЧАТЬ (ИСПРАВЛЕННЫЙ МЕТОД) ---
    
    def print_tree_structure(self):
        """
        Печатает структуру RBT по уровням с ключом и цветом.
        Исправлена логика обхода по уровням для корректного отображения.
        """
        if self.root == self.NIL:
            print("\nСтруктура Красно-черного дерева (ключ|Цвет)")
            print("[ ]")
            print("----------------------------------------\n")
            return
        
        print("\nСтруктура Красно-черного дерева (ключ|Цвет)")
        EMPTY_PRINT = "[ ]"
        nodes_to_process = deque([self.root])
        
        while nodes_to_process:
            level_size = len(nodes_to_process)
            current_level_output = []
            next_level_has_non_nil = False
            temp_queue = deque()
            
            for _ in range(level_size):
                node = nodes_to_process.popleft()
                
                if node == self.NIL:
                    current_level_output.append(EMPTY_PRINT)
                    # Потомки NIL-узла не добавляются в очередь.
                else:
                    color_str = "R" if node.color == RED else "B"
                    # parent_key = f"P:{node.parent.key}" if node.parent != self.NIL else "P:NIL" # для отладки
                    current_level_output.append(f"[{node.key}|{color_str}]")
                    
                    # Всегда добавляем потомков в temp_queue
                    temp_queue.append(node.left)
                    temp_queue.append(node.right)
                    
                    # Проверяем, есть ли не-NIL узлы на следующем уровне, чтобы знать, когда остановиться
                    if node.left != self.NIL or node.right != self.NIL:
                        next_level_has_non_nil = True
                        
            if not current_level_output:
                break

            print(" ".join(current_level_output))
            
            # Остановка, если следующий уровень состоит только из NIL-узлов
            if not next_level_has_non_nil and all(n == self.NIL for n in temp_queue):
                 break 

            # Переносим узлы из временной очереди в основную для следующей итерации
            nodes_to_process = temp_queue 
            
        print("----------------------------------------\n")

# --- ФУНКЦИИ ИНТЕРФЕЙСА (АДАПТИРОВАНЫ ДЛЯ RedBlackTree) ---

def build_tree_from_input(rbt):
    while True:
        try:
            user_input = input("Введите ключи через запятую (напр.: 50, 30, 70, 20): ")
            keys = [int(k.strip()) for k in user_input.split(',')]
            
            # Пересоздаем RBT, чтобы сбросить корень
            rbt.__init__() 
            
            for key in keys:
                rbt.insert(key)
            print(f"\nДерево построено из {len(keys)} элементов.")
            rbt.print_tree_structure()
            return
        except ValueError:
            print("Ошибка ввода. Пожалуйста, вводите только целые числа, разделенные запятыми.")
        except Exception as e:
            print(f"Произошла неизвестная ошибка: {e}")

def get_key_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Неверный ввод. Пожалуйста, введите целое число.")

def display_menu():
    print("\n" + "="*40)
    print("      МЕНЮ ОПЕРАЦИЙ КЧ-ДЕРЕВА (RBT)")
    print("="*40)
    print("1. Построить новое дерево")
    print("2. Вставить элемент")
    print("3. Удалить элемент")
    print("4. Показать текущую структуру дерева")
    print("0. Выход")
    print("="*40)

def run_rbt_app():
    rbt = RedBlackTree()
    
    print("КРАСНО-ЧЕРНОЕ ДЕРЕВО (Red-Black Tree)")
    build_tree_from_input(rbt) 
    
    while True:
        display_menu()
        choice = input("Выберите операцию (0-4): ")
        
        if choice == '0':
            print("\nРабота завершена")
            break
            
        if rbt.root == rbt.NIL and choice not in ('1', '4'):
            print("Сначала постройте или вставьте элементы в дерево.")
            continue
            
        try:
            if choice == '1':
                build_tree_from_input(rbt)
            elif choice == '2':
                key = get_key_input("Введите ключ для вставки: ")
                rbt.insert(key)
                print(f"Ключ {key} вставлен и дерево сбалансировано.")
                rbt.print_tree_structure()
            elif choice == '3':
                key = get_key_input("Введите ключ для удаления: ")
                rbt.delete(key)
                rbt.print_tree_structure()
            elif choice == '4':
                rbt.print_tree_structure()
            else:
                print("Неверный выбор. Пожалуйста, выберите номер операции из меню (0-4).")
        except Exception as e:
            print(f"Произошла ошибка во время выполнения операции: {e}")

if __name__ == "__main__":
    run_rbt_app()
