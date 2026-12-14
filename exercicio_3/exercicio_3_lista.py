import time

class Node:
    def __init__(self,  value):
        self.value = value
        self.left = None
        self.right = None


class DupledLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._tamanho = 0

    def insert_tail(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = self.tail = new_node
        else:
            new_node.left = self.tail
            self.tail.right = new_node
            self.tail = new_node
        self._tamanho += 1

    def insert_head(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = self.tail = new_node
        else:
            new_node.right = self.head
            self.head.left = new_node
            self.head = new_node
        self._tamanho += 1

    def search(self, value):
        actual = self.head
        while actual:
            if actual.value == value:
                return actual
            actual = actual.right
        return None

    def _disconnect_node(self, node):
        if node.left:
            node.left.right = node.right
        else:
            self.head = node.right

        if node.right:
            node.right.left = node.left
        else:
            self.tail = node.left

        node.right = node.left = None

        self._tamanho -= 1
        return node.value

    def remove(self, value):
        node = self.search(value)
        if node is None:
            raise ValueError(f"{value!r} não está na lista")
        return self._disconnect_node(node)
        
    def show_forward(self):
        values = []
        actual = self.head
        while actual:
            values.append(actual.value)
            actual = actual.right
        return values

    def show_backward(self):
        values = []
        actual = self.tail
        while actual:
            values.append(actual.value)
            actual = actual.left
        return values

    def __len__(self):
        return self._tamanho


def formatar(valores):
    return " → ".join(str(v) for v in valores)


def medir_busca(lista, valor, repeticoes=10):
    inicio = time.perf_counter()
    for _ in range(repeticoes):
        lista.search(valor)
    fim = time.perf_counter()
    return (fim - inicio) / repeticoes * 1000


def teste_obrigatorio():
    print("=== Sequência obrigatória ===")
    lista = DupledLinkedList()
    for valor in (10, 20, 30, 40, 50):
        lista.insert_tail(valor)
    lista.remove(30)

    print(formatar(lista.show_forward()))
    print(formatar(lista.show_backward()))


def teste_desempenho(n=100_000):
    print(f"\n=== Teste adicional: {n:,} elementos ===".replace(",", "."))
    lista = DupledLinkedList()

    inicio = time.perf_counter()
    for i in range(n):
        lista.insert_tail(i)
    tempo_insercao = (time.perf_counter() - inicio) * 1000
    print(f"Inserção de {len(lista)} elementos: {tempo_insercao:.2f} ms")

    alvos = {
        "início": 10,
        "meio": n // 2,
        "final": n - 10,
    }

    for posicao, valor in alvos.items():
        tempo = medir_busca(lista, valor)
        print(f"Busca próxima ao {posicao:<7} (valor {valor:>6}): {tempo:.4f} ms")


if __name__ == "__main__":
    teste_obrigatorio()
    teste_desempenho()