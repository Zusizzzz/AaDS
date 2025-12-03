from collections import deque
import math

class Node:
    """
    Класс, представляющий узел АВЛ-дерева.
    Добавлен атрибут 'height' для отслеживания высоты поддерева.
    """
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    """
    Класс, реализующий АВЛ-дерево (самобалансирующееся BST)
    с операциями вставки и удаления.
    """
    def __init__(self):
        self.root = None

    # Инструменты для балансировки

    def _get_height(self, node):
        """Безопасно возвращает высоту узла (или 0, если узел None)."""
        if not node:
            return 0
        return node.height

    def _get_balance(self, node):
        """Возвращает фактор баланса (разница высот левого и правого поддеревьев)."""
        if not node:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def _update_height(self, node):
        """Обновляет высоту узла."""
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))

    # Операции вращения
    
    def _rotate_right(self, y):
        """Правое вращение вокруг узла y. """
        x = y.left
        T2 = x.right

        # Выполняем вращение
        x.right = y
        y.left = T2

        # Обновляем высоты (снизу вверх)
        self._update_height(y)
        self._update_height(x)

        # x становится новым корнем поддерева
        return x

    def _rotate_left(self, x):
        """Левое вращение вокруг узла x. """
        y = x.right
        T2 = y.left

        # Выполняем вращение
        y.left = x
        x.right = T2

        # Обновляем высоты (снизу вверх)
        self._update_height(x)
        self._update_height(y)

        # y становится новым корнем поддерева
        return y

    # Операция вставки

    def insert(self, key):
        """Публичный метод для вставки нового ключа в дерево."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        # 1. Выполняем стандартную вставку BST
        if node is None:
            return Node(key)

        if key <= node.key:
            node.left = self._insert_recursive(node.left, key)
        else:
            node.right = self._insert_recursive(node.right, key)

        # 2. Обновляем высоту текущего узла
        self._update_height(node)

        # 3. Получаем фактор баланса
        balance = self._get_balance(node)

        # 4. Выполняем вращения (если необходимо)

        # Правое вращение
        if balance > 1 and key <= node.left.key:
            return self._rotate_right(node)

        # Левое вращение
        if balance < -1 and key > node.right.key:
            return self._rotate_left(node)

        # Большое правое вращение
        if balance > 1 and key > node.left.key:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Большое левое вращение
        if balance < -1 and key <= node.right.key:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    # Операция удаления
    
    def _find_min_node(self, node):
        """Вспомогательный метод для поиска минимального узла."""
        current = node
        while current and current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """Публичный метод для удаления ключа из дерева."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        # 1. Выполняем стандартное удаление BST
        if node is None:
            return node

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else: # Нашли узел для удаления (key == node.key)
            
            # 0 или 1 потомок
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            # 2 потомка: заменяем минимальным элементом из правого поддерева
            min_node_right = self._find_min_node(node.right)
            node.key = min_node_right.key
            node.right = self._delete_recursive(node.right, min_node_right.key)

        # Если дерево пустое после удаления (например, удалили корень с 0 или 1 потомком)
        if node is None:
            return node

        # 2. Обновляем высоту текущего узла
        self._update_height(node)

        # 3. Получаем фактор баланса
        balance = self._get_balance(node)

        # 4. Выполняем вращения для балансировки после удаления (4 случая)

        # Правое вращение
        if balance > 1 and self._get_balance(node.left) >= 0:
            return self._rotate_right(node)

        # Большое правое вращение
        if balance > 1 and self._get_balance(node.left) < 0:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Левое вращение
        if balance < -1 and self._get_balance(node.right) <= 0:
            return self._rotate_left(node)

        # Большое левое вращение
        if balance < -1 and self._get_balance(node.right) > 0:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    # Метод для печати дерева по уравням
            
    def print_tree_structure(self):
        """Печатает структуру AVL-дерева по уровням с высотой и фактором баланса."""
        if self.root is None:
            print("[ ]")
            print("----------------------------------------\n")
            return
        
        print("\nСтруктура AVL-дерева (ключ|H:высота|B:баланс)")
        EMPTY_SLOT = None
        EMPTY_PRINT = "[ ]"
        nodes_to_process = deque([self.root])
        
        while nodes_to_process:
            level_size = len(nodes_to_process)
            current_level_output = []
            has_non_empty_node = False
            
            for _ in range(level_size):
                node = nodes_to_process.popleft()
                
                if node is None:
                    current_level_output.append(EMPTY_PRINT)
                    nodes_to_process.append(None)
                    nodes_to_process.append(None)
                else:
                    balance = self._get_balance(node)
                    current_level_output.append(f"[{node.key}|H:{node.height}|B:{balance}]")
                    has_non_empty_node = True
                    
                    nodes_to_process.append(node.left if node.left else EMPTY_SLOT)
                    nodes_to_process.append(node.right if node.right else EMPTY_SLOT)

            if not has_non_empty_node:
                break
                
            print(" ".join(current_level_output))
            
        print("----------------------------------------\n")

# Функции интерфейса(адаптированы для AVLtree)

def build_tree_from_input(avl_tree):
    while True:
        try:
            user_input = input("Введите ключи через запятую (напр.: 50, 30, 70, 20): ")
            keys = [int(k.strip()) for k in user_input.split(',')]
            avl_tree.root = None  
            for key in keys:
                avl_tree.insert(key)
            print(f"\nДерево построено из {len(keys)} элементов.")
            avl_tree.print_tree_structure()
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
    print("        МЕНЮ ОПЕРАЦИЙ AVL-ДЕРЕВА")
    print("="*40)
    print("1. Построить новое дерево")
    print("2. Вставить элемент")
    print("3. Удалить элемент")
    print("4. Показать текущую структуру дерева")
    print("0. Выход")
    print("="*40)

def run_avl_app():
    avl_tree = AVLTree()
    
    print("АВЛ-ДЕРЕВО (AVL Tree)")
    build_tree_from_input(avl_tree) 
    
    while True:
        display_menu()
        choice = input("Выберите операцию (0-4): ")
        
        if choice == '0':
            print("\nРабота завершена")
            break
            
        if avl_tree.root is None and choice not in ('1', '4'):
            print("Сначала постройте или вставьте элементы в дерево.")
            continue
            
        try:
            if choice == '1':
                build_tree_from_input(avl_tree)
            elif choice == '2':
                key = get_key_input("Введите ключ для вставки: ")
                avl_tree.insert(key)
                print(f"Ключ {key} вставлен и дерево сбалансировано.")
                avl_tree.print_tree_structure()
            elif choice == '3':
                key = get_key_input("Введите ключ для удаления: ")
                avl_tree.delete(key)
                print(f"Ключ {key} удален и дерево сбалансировано.")
                avl_tree.print_tree_structure()
            elif choice == '4':
                avl_tree.print_tree_structure()
            else:
                print("Неверный выбор. Пожалуйста, выберите номер операции из меню (0-4).")
        except Exception as e:
            print(f"Произошла ошибка во время выполнения операции: {e}")

if __name__ == "__main__":
    run_avl_app()
