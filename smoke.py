"""Test su copie temporanee dei dataset sintetici. Nessuna modifica ai notebook."""
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

import sklearn.model_selection as ms
import torch

torch.set_num_threads(2)
torch.manual_seed(42)
original_search = ms.GridSearchCV


def small_search(estimator, param_grid, **kwargs):
    """Limita la ricerca alla prima combinazione e a due fold."""
    kwargs.update(cv=2, error_score="raise")
    if isinstance(param_grid, list):
        param_grid = param_grid[0]
    return original_search(estimator, {k: [v[0]] for k, v in param_grid.items()}, **kwargs)


ms.GridSearchCV = small_search
root = Path(__file__).resolve().parent
notebooks = sorted(root.glob('*/*.ipynb'))
assert len(notebooks) == 5
for f in notebooks:
    with tempfile.TemporaryDirectory() as temp:
        dest = Path(temp)
        shutil.copytree(f.parent / "demo", dest / "demo")
        for module in f.parent.glob("*.py"):
            shutil.copy(module, dest)
        ns = {}
        sys.modules.pop("torchnn", None)
        sys.path.insert(0, temp)
        os.chdir(temp)
        try:
            for i, cell in enumerate(json.loads(f.read_text())["cells"]):
                if cell["cell_type"] == "code":
                    code = re.sub(r"epochs\s*=\s*\d+", "epochs=1", "".join(cell["source"]))
                    exec(compile(code, f"{f.name} cell {i}", "exec"), ns)
            print("PASS", f.name, flush=True)
        finally:
            os.chdir(root)
            sys.path.pop(0)
