from pathlib import Path
import re

# 1) Welche Dateien grundsätzlich relevant sind
FILE_MAP = {
    "pipeline": "src/pointcloud_project/pipeline.py",
    "clustering": "src/pointcloud_project/clustering.py",
    "filters": "src/pointcloud_project/filters.py",
    "io": "src/pointcloud_project/io.py",
    "visualization": "src/pointcloud_project/visualization.py",
    "cli": "src/pointcloud_project/cli.py",
}


# 2) Welche Dateien zum Task passen
def pick_files(task: str):
    task = task.lower()

    selected = set()

    for key, file in FILE_MAP.items():
        if key in task:
            selected.add(file)

    # Fallback: immer pipeline
    if not selected:
        selected.add(FILE_MAP["pipeline"])

    return list(selected)


# 3) Nur wichtige Code-Teile extrahieren
def extract_code_blocks(code: str):
    pattern = re.compile(r"^(class|def)\s+\w+", re.MULTILINE)
    matches = list(pattern.finditer(code))

    if not matches:
        return code[:1000]

    blocks = []

    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(code)

        blocks.append(code[start:end].strip())

    return "\n\n".join(blocks)


# 4) Hauptfunktion: gibt fertigen Kontext zurück
def load_code_context(task: str):
    files = pick_files(task)

    context = []

    for file in files:
        path = Path(file)

        if path.exists():
            code = path.read_text(encoding="utf-8")
            reduced = extract_code_blocks(code)

            context.append(f"\n--- {file} ---\n{reduced}\n")

    return "\n".join(context)