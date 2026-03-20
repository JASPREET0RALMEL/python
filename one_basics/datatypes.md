# Object types / Data types

- Number : 1234, 3.14, -0.5, 1+2j, 0b111, 0o123, 0x1a, Decimal('0.1'), Fraction(1, 3)
- String : "Hello", 'World', """This is a string""", r"Raw string with \n", b'a\x01c', "Bob's", u'sp\xc4m'
- List : [1, 2, 3], ['a', 'b', 'c'], [1, 'a', 3.14, ['2', 'three']], [], list(range(5))
- Tuple : (1, 2, 3), ('a', 'b', 'c'), (1, 'a', 3.14, ['2', 'three']), (), tuple(range(5)), namedtuple('Point', ['x', 'y'])
-dictionary : {'name': 'Alice', 'age': 30}, dict(a=1, b=2), {1: 'one', 2: 'two'}, dict(zip(['x', 'y'], [10, 20]))

- Set : {1, 2, 3}, {'a', 'b', 'c'}, set([1, 2, 3]), frozenset([1, 2, 3])

-file : open('file.txt', 'r'), open('file.txt', 'w'), open('file.txt', 'rb')

-Boolean : True, False, bool(1), bool(0), bool([]), bool([1]), bool(''), bool('text')

-none : None, type(None)
-functions, modules, classes

-advanced types : complex, Decimal, Fraction, namedtuple, defaultdict, Counter, deque, decorators, generators,  iterators, generators, async functions, metaprogramming