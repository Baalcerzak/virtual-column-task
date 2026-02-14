import pandas as pd
import re


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
     
    if not re.match(r'^[A-Za-z_]+$', new_column):
        return pd.DataFrame([])

    for col in df.columns:
        if not re.match(r'^[A-Za-z_]+$', col):
            return pd.DataFrame([])

    role = role.strip()

    operators = ['+', '-', '*']
    found_operators = [op for op in operators if op in role]

    if len(found_operators) != 1:
        return pd.DataFrame([])

    operator = found_operators[0]

    parts = role.split(operator)
    if len(parts) != 2:
        return pd.DataFrame([])

    col1 = parts[0].strip()
    col2 = parts[1].strip()

    if not re.match(r'^[A-Za-z_]+$', col1):
        return pd.DataFrame([])

    if not re.match(r'^[A-Za-z_]+$', col2):
        return pd.DataFrame([])

    if col1 not in df.columns or col2 not in df.columns:
        return pd.DataFrame([])

    result = df.copy()

    if operator == '+':
        result[new_column] = result[col1] + result[col2]
    elif operator == '-':
        result[new_column] = result[col1] - result[col2]
    elif operator == '*':
        result[new_column] = result[col1] * result[col2]

    return result


