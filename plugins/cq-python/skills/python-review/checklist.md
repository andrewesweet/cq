# Python Review Checklist

## 1. Style (Google Python Style Guide)

- PEP 8 compliance (naming, spacing, line length)
- `snake_case` for functions, variables, and modules
- `PascalCase` for classes
- Google-style docstrings on all public functions and classes
- Imports ordered: stdlib, third-party, local (isort)
- No wildcard imports (`from module import *`)

## 2. Security

- No `eval()` or `exec()` with untrusted input
- No `subprocess` with `shell=True` and untrusted input
- No hardcoded credentials, tokens, or secrets
- No SQL string concatenation (use parameterized queries)
- Safe deserialization (no `pickle.loads` on untrusted data)
- Proper input validation at system boundaries

## 3. Type Safety

- Type hints on all public function signatures
- Specific exception types (no bare `except:` or `except Exception`)
- Avoid `Any` type where a more specific type is possible
- Use `Optional[T]` or `T | None` explicitly for nullable values
- Proper use of generics for container types
- Pyright clean at standard mode (automated via cq python check)

## 4. Performance

- List/dict/set comprehensions over manual loops where clearer
- Generators for large sequences (`yield` or generator expressions)
- Efficient data structures (set for membership, dict for lookup)
- No repeated expensive work inside loops
- Avoid unnecessary copies of large data structures

## 5. API Design

- Clear function signatures with descriptive parameter names
- No mutable default arguments (`def f(x=[])`)
- Single Responsibility Principle — one function, one job
- Proper error messages in exceptions
- Consistent return types (don't return `None` or `str` from same function)
- Use `dataclass` or `NamedTuple` for structured data over raw dicts
