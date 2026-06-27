import pytest
from solution import Stack

def test_stack_push():
    stack = Stack()
    stack.push('a')
    assert stack.stack == ['a']
    stack.push('b')
    assert stack.stack == ['a', 'b']

def test_stack_pop():
    stack = Stack()
    stack.push('a')
    stack.push('b')
    assert stack.pop() == "Element b popped from stack."
    assert stack.pop() == "Element a popped from stack."
    assert stack.pop() == "Stack is empty"

def test_stack_display():
    stack = Stack()
    assert stack.display() == "Stack is empty"
    stack.push('a')
    stack.push('b')
    assert stack.display() == "Stack elements: ['a', 'b']"

def test_stack_push_boundary():
    stack = Stack()
    stack.push(2**31 - 1)
    assert stack.stack == [2**31 - 1]

def test_stack_pop_empty():
    stack = Stack()
    assert stack.pop() == "Stack is empty"

def test_stack_push_none():
    stack = Stack()
    stack.push(None)
    assert stack.stack == [None]
    assert stack.pop() == "Element None popped from stack."
    assert stack.pop() == "Stack is empty"

def test_stack_multiple_operations():
    stack = Stack()
    stack.push('x')
    stack.push('y')
    assert stack.pop() == "Element y popped from stack."
    stack.push('z')
    assert stack.display() == "Stack elements: ['x', 'z']"