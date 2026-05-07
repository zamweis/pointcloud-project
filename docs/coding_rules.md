# Coding Rules (AI-optimized, stable & practical)

---

## 1. Python Version

- Python ≥ 3.10
- Prefer modern Python features:
  - f-strings
  - pathlib
  - dataclasses (only when useful)

---

## 2. Dependencies

### Core libraries:

- Open3D
- NumPy
- PyYAML

### Rules:

- Keep dependencies minimal
- Prefer Python standard library whenever possible
- Only add new libraries if clearly required for functionality

---

## 3. Project Structure

### Core structure:

- `src/pointcloud_project/` → main implementation
- `scripts/` → experiments and helper scripts
- `docs/` → documentation
- `tmp/` → temporary outputs

### Important rules:

- Core logic MUST stay in `src/`
- `scripts/` is only for testing and experiments
- No production logic inside `scripts/`

---

## 4. Naming Conventions

- `snake_case` → functions, variables, files
- `PascalCase` → classes
- Use descriptive names (avoid abbreviations)
- Avoid magic numbers → always use constants

---

## 5. Code Style

- Prefer simple and readable code
- Each function must do exactly one thing
- Avoid unnecessary abstraction
- Avoid overengineering or premature optimization
- Build minimal working solutions first, improve later if needed

---

## 6. Documentation

- Use docstrings for public functions and classes
- Keep docstrings short:
  - what it does
  - why it exists
- Do NOT document obvious implementation details

---

## 7. Logging & Debugging

- Use `print()` only for quick debugging
- Use Python `logging` only when necessary
- Keep logging simple and readable
- Do NOT build custom logging frameworks

---

## 8. AI-Assisted Development (IMPORTANT)

This project is AI-driven and uses AI to accelerate development.

Use `tools/ai_cli.py` for:

- code generation
- refactoring
- architecture suggestions

---

## AI Prompt Style (CRITICAL)

When prompting AI for code:

- Always request minimal working implementations
- Do NOT include tests unless explicitly requested
- Do NOT include CLI usage unless explicitly requested
- Do NOT expand scope beyond the given task
- Prefer correctness + simplicity over completeness

---

### Good Prompt Example:

```text
Code:
<relevant code>

Task:
Implement ICP registration function using Open3D
```

### Bad AI Behavior (must be avoided):

- generating full applications without request
- adding test suites automatically
- adding CLI wrappers
- overengineering architecture
- changing project structure without instruction
