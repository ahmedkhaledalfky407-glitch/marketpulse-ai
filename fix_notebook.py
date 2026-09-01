import json
import os

path = r'c:/Users/Admin/Downloads/AI-Powered-Marketplace-Intelligence-Platform-main/AI-Powered-Marketplace-Intelligence-Platform-main/domains/olist_marketing_funnel/06_machine_learning/06_phase06_machine_learning_notebook.ipynb'
with open(path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        for i, line in enumerate(source):
            if 'DATA_PATH     = Path(' in line:
                source[i] = 'import os\nbase_dir = Path(os.getcwd())\nwhile base_dir.name != "AI-Powered-Marketplace-Intelligence-Platform-main" and base_dir.parent != base_dir:\n    base_dir = base_dir.parent\nDATA_PATH = base_dir / "datasets" / "processed" / "processed" / "marketing_funnel" / "mql_unified_analytical_dataset.csv"\n'

with open(path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
