# atividade_1.py
"""
Script para construir e visualizar árvores de expressões matemáticas.
Requisitos:
- Árvores fixas e aleatórias
- Visualização usando graphviz
- Conversão de expressão linear para árvore binária
"""

from graphviz import Digraph
import random
import operator

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def precedence(op):
    if op in ['+', '-']:
        return 1
    if op in ['*', '/']:
        return 2
    return 0

def build_expression_tree(expression):
    values = []
    ops = []

    tokens = expression.replace('(', ' ( ').replace(')', ' ) ').split()

    def apply_op():
        op = ops.pop()
        right = values.pop()
        left = values.pop()
        values.append(Node(op, left, right))

    for token in tokens:
        if token.isdigit():
            values.append(Node(token))
        elif token == '(':
            ops.append(token)
        elif token == ')':
            while ops and ops[-1] != '(':
                apply_op()
            ops.pop()
        else:
            while ops and precedence(ops[-1]) >= precedence(token):
                apply_op()
            ops.append(token)

    while ops:
        apply_op()

    return values[-1]

def visualize_tree(root, filename):
    dot = Digraph()

    def add_nodes(node):
        if node is None:
            return
        dot.node(str(id(node)), node.value)
        if node.left:
            dot.edge(str(id(node)), str(id(node.left)))
            add_nodes(node.left)
        if node.right:
            dot.edge(str(id(node)), str(id(node.right)))
            add_nodes(node.right)

    add_nodes(root)
    dot.render(filename, format='png', cleanup=True)

def generate_random_expression():
    nums = [str(random.randint(1, 9)) for _ in range(3)]
    ops_set = ['+', '-', '*']
    ops = [random.choice(ops_set) for _ in range(2)]
    expression = f"( {nums[0]} {ops[0]} {nums[1]} ) {ops[1]} {nums[2]}"
    return expression

if __name__ == "__main__":
    expr_fixed = "( 7 + 3 ) * ( 5 - 2 )"
    tree_fixed = build_expression_tree(expr_fixed)
    visualize_tree(tree_fixed, "arvore_fixa")
    print("Árvore fixa gerada: arvore_fixa.png")

    expr_random = generate_random_expression()
    print(f"Expressão aleatória gerada: {expr_random}")
    tree_random = build_expression_tree(expr_random)
    visualize_tree(tree_random, "arvore_randomica")
    print("Árvore randômica gerada: arvore_randomica.png")
