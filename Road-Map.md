# Python Roadmap: Basics to Advanced

A comprehensive list of Python concepts progressing from foundational topics to advanced features, incorporating all the technical, coding, and database topics from the HCL Placement Preparation Guide.

* **Python Fundamentals**
  * Syntax and indentation rules
  * Variables and naming conventions
  * Core data types (integers, floats, strings, booleans)
  * Type casting and dynamic typing
  * Operators (arithmetic, comparison, logical, assignment, bitwise, membership, identity—including `is` vs. `==`)
  * Input/output operations (`input()`, `print()`)

* **Control Flow and Loops**
  * Conditional statements (`if`, `elif`, `else`)
  * Loops (`for`, `while`)
  * Loop control statements (`break`, `continue`, `pass`)
  * Iteration logic and nested loops (used in prime checks, Fibonacci series, and pattern problems)

* **Strings**
  * String indexing and slicing (used for reversing strings and checking palindromes)
  * String immutability
  * Built-in string methods and manipulation (used in anagram checks and character/word counting)
  * String formatting (f-strings, `.format()`, `%` formatting)

* **Core Data Structures & Memory Concepts**
  * **Lists:** creation, indexing, slicing, built-in methods, sorting, finding largest/second-largest elements
  * **Tuples:** immutability, packing/unpacking, differences between lists and tuples
  * **Sets:** uniqueness, set operations (intersection/common elements, union, difference), removing duplicates
  * **Dictionaries:** key-value pairs, hashing, frequency counting (characters/words), sorting dictionaries by values, pair-sum lookups
  * Mutability vs. immutability across data types
  * Shallow copy vs. deep copy (`copy` module)

* **Functions and Modularity**
  * Defining functions, parameters, and `return` values
  * Argument types (positional, keyword, default, variable-length `*args` and `**kwargs`)
  * Variable scope (LEGB rule: Local, Enclosing, Global, Built-in)
  * Recursion (e.g., recursive factorial)
  * Anonymous `lambda` functions
  * Built-in functional tools (`map()`, `filter()`, `reduce()`, `zip()`, `enumerate()`)
  * Modules and packages (`import`, `from ... import`, standard built-in modules like `math`, `collections`, `random`, `os`, `sys`)

* **Object-Oriented Programming (OOP)**
  * Classes and objects
  * Constructors (`__init__`) and `self`
  * Instance vs. class variables and methods (`@classmethod`, `@staticmethod`)
  * **Encapsulation:** access modifiers (public, protected `_`, private `__`) and property decorators
  * **Inheritance:** single, multiple, multilevel inheritance, and `super()`
  * **Polymorphism:** method overriding, duck typing, and operator overloading (dunder/magic methods like `__str__`, `__len__`)
  * **Abstraction:** Abstract Base Classes (`abc` module)

* **File Handling & Exception Handling**
  * **Exception Handling:** `try`, `except`, `else`, `finally`, raising exceptions (`raise`), built-in vs. custom exceptions
  * **File Handling:** opening, reading, writing, and appending files (`open()`, `read()`, `readline()`, `write()`), file modes, and context managers (`with` statement)
  * Working with structured files (`csv`, `json`)

* **Intermediate & Advanced Python**
  * Comprehensions (list, dictionary, and set comprehensions)
  * **Iterators & Generators:** iterator protocol (`__iter__`, `__next__`), generator functions (`yield`), and generator expressions
  * **Decorators:** higher-order functions, closures, creating and chaining function decorators (`@decorator`)
  * Regular expressions (`re` module)
  * Concurrency and parallelism basics (`threading`, `multiprocessing`, `asyncio`)
  * Memory management and garbage collection
  * Intro to data/numerical libraries (such as NumPy arrays vs. Python lists)

* **Database & SQL Integration (Covered in the Guide's Python Track)**
  * DBMS and RDBMS fundamentals, database normalization, and constraints
  * Keys (Primary Key, Foreign Key) and data types (`CHAR` vs. `VARCHAR`)
  * SQL command categories (DDL, DML, DCL, TCL) and `DELETE` vs. `DROP` vs. `TRUNCATE`
  * Filtering, grouping, and sorting (`WHERE` vs. `HAVING`, `GROUP BY`, `ORDER BY`, `DISTINCT`, `BETWEEN`, `UNION`/`UNION ALL`)
  * Aggregate functions (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`)
  * Joins (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, `FULL JOIN`)
  * Subqueries, nested queries, finding Nth-highest values, and identifying duplicate records
  * Views, indexes, stored procedures, and triggers
  * Connecting Python to databases (e.g., `sqlite3`, `mysql-connector`, or `psycopg2` for executing queries)