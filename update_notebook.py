import json

path = r'c:/Users/Admin/Downloads/AI-Powered-Marketplace-Intelligence-Platform-main/AI-Powered-Marketplace-Intelligence-Platform-main/domains/olist_marketing_funnel/06_machine_learning/06_phase06_machine_learning_notebook.ipynb'

with open(path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] != 'code': continue
    src = "".join(cell['source'])

    # 1. Imports
    if 'from sklearn.preprocessing import OneHotEncoder' in src and 'TargetEncoder' not in src:
        src = src.replace('from sklearn.preprocessing import OneHotEncoder', 
                          'from sklearn.preprocessing import OneHotEncoder, TargetEncoder')
        src = src.replace('from sklearn.ensemble import GradientBoostingClassifier', 
                          'from sklearn.ensemble import GradientBoostingClassifier, HistGradientBoostingClassifier')

    # 2. Leaky cols
    if 'LEAKY_COLS = [' in src and 'landing_page_id' in src:
        src = src.replace("'mql_id', 'first_contact_date', 'landing_page_id'", "'mql_id', 'first_contact_date'")

    # 3. Categorical features
    if 'CATEGORICAL_FEATURES = [' in src and 'origin' in src and 'landing_page_id' not in src:
        src = src.replace("'origin', 'channel_name',", "'landing_page_id', 'origin', 'channel_name',")

    # 4. Preprocessor
    if 'OneHotEncoder(handle_unknown=' in src:
        src = src.replace("OneHotEncoder(handle_unknown='ignore', sparse_output=False)", 
                          "TargetEncoder(target_type='binary', smooth='auto')")

    # 5. Model
    if 'GradientBoostingClassifier(' in src and 'HistGradientBoostingClassifier' not in src:
        src = src.replace("GradientBoostingClassifier(\n        n_estimators=100, max_depth=3, learning_rate=0.1,\n        subsample=0.8, random_state=42\n    )",
                          "HistGradientBoostingClassifier(\n        max_iter=200, learning_rate=0.05, max_leaf_nodes=31, random_state=42\n    )")
        src = src.replace("Gradient Boosting (5-fold CV)", "Hist Gradient Boosting (5-fold CV)")
        src = src.replace("# ── Gradient Boosting ─────────────────────────────────────────────────────────", "# ── Hist Gradient Boosting ─────────────────────────────────────────────────────────")

    # 6. Comparison table
    if "'Gradient Boosting'" in src:
        src = src.replace("'Gradient Boosting'", "'Hist Gradient Boosting'")
        src = src.replace("Selected model: Gradient Boosting", "Selected model: Hist Gradient Boosting")

    # Final predictions text
    if "'Gradient Boosting (Selected)': y_pred_gb" in src:
        src = src.replace("'Gradient Boosting (Selected)'", "'Hist Gradient Boosting (Selected)'")

    # Reconstruct cell source
    lines = src.split('\n')
    new_source = []
    for i, line in enumerate(lines):
        if i < len(lines) - 1:
            new_source.append(line + '\n')
        else:
            if line: new_source.append(line)
    cell['source'] = new_source

with open(path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
