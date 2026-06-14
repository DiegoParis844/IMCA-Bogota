"""
Utilidades para mostrar datos faltantes (NA) en DataFrames.
Usar desde notebooks o scripts: `from missing_utils import missing_summary, plot_missing_heatmap`
"""

from typing import Optional
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

try:
    import seaborn as sns
except Exception:
    sns = None

try:
    import missingno as msno
except Exception:
    msno = None


def missing_summary(df: pd.DataFrame, top_n: Optional[int] = None) -> pd.DataFrame:
    """Devuelve y muestra un resumen de valores faltantes por columna.

    - `top_n`: si se indica, muestra solo las `top_n` columnas con más faltantes.
    Retorna un DataFrame con columnas `missing` y `percent`.
    """
    total = df.isna().sum()
    percent = 100 * total / len(df)
    summary = pd.DataFrame({"missing": total, "percent": percent})
    summary = summary[summary["missing"] > 0].sort_values("missing", ascending=False)
    if top_n is not None:
        summary = summary.head(top_n)
    print(summary)
    return summary


def missing_by_row(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Muestra las filas con más valores faltantes.

    Retorna un DataFrame con índice original y la cuenta de faltantes por fila.
    """
    row_missing = df.isna().sum(axis=1)
    out = row_missing.sort_values(ascending=False).head(top_n).to_frame(name="missing_count")
    print(out)
    return out


def plot_missing_heatmap(df: pd.DataFrame, figsize=(12, 6), cmap: str = "viridis") -> None:
    """Dibuja un heatmap simple de valores faltantes (True = faltante).

    Si `seaborn` no está instalado, usa matplotlib básico.
    """
    mask = df.isna()
    plt.figure(figsize=figsize)
    if sns is not None:
        sns.heatmap(mask.T, cbar=False, cmap=cmap)
    else:
        plt.imshow(mask.T, aspect="auto", cmap=plt.get_cmap(cmap))
        plt.yticks(range(mask.shape[1]), df.columns)
    plt.xlabel("Filas")
    plt.ylabel("Columnas")
    plt.title("Mapa de valores faltantes (True = faltante)")
    plt.tight_layout()
    plt.show()


def plot_missing_matrix(df: pd.DataFrame) -> None:
    """Usa `missingno.matrix` si está disponible, sino indica cómo instalarla."""
    if msno is None:
        raise RuntimeError("missingno no está instalado. Instala con: pip install missingno")
    msno.matrix(df)


def extract_rows_with_missing(df: pd.DataFrame, subset: Optional[list] = None, how: str = "any", save_path: Optional[str] = None) -> pd.DataFrame:
    """Extrae y devuelve las filas que contienen valores faltantes.

    Args:
        df: DataFrame de entrada.
        subset: lista de columnas a considerar (por defecto todas).
        how: 'any' (por fila hay al menos un NaN) o 'all' (todas las columnas en subset son NaN).
        save_path: si se provee, guarda el resultado en CSV en esta ruta.

    Retorna un DataFrame con las filas que cumplen la condición.
             Incluye el índice de las filas originales como primera columna.
    """
    if how not in ("any", "all"):
        raise ValueError("`how` debe ser 'any' o 'all'.")

    if subset is None:
        if how == "any":
            mask = df.isna().any(axis=1)
        else:
            mask = df.isna().all(axis=1)
    else:
        if how == "any":
            mask = df[subset].isna().any(axis=1)
        else:
            mask = df[subset].isna().all(axis=1)

    out = df.loc[mask].copy()
    # Incluir el índice numérico posicional del DataFrame original como columna
    out.insert(0, "índice_fila", np.where(mask)[0])
    if save_path:
        out.to_csv(save_path, index=False)
    print(f"Filas extraídas: {len(out)}")
    return out


__all__ = [
    "missing_summary",
    "missing_by_row",
    "plot_missing_heatmap",
    "plot_missing_matrix",
    "extract_rows_with_missing",
]
