import shutil
from typing import List
from rich.console import Console  # type: ignore
from rich.table import Table  # type: ignore
from src.api.data_processing import (
    get_departamentos,
    get_municipios,
    get_cultivos,
)

def get_user_input(df):
    """
    Obtiene la entrada del usuario de forma interactiva desde la línea de comandos.

    Args:
        df (pandas.DataFrame): El DataFrame con los datos.

    Returns:
        tuple: Una tupla con departamento, municipio, cultivo y número de registros.
    """
    # 1. Seleccionar departamento (delegando la consulta al módulo de datos)
    departamentos = get_departamentos(df)
    print("Seleccione un departamento:")
    for i, dept in enumerate(departamentos):
        print(f"{i + 1}. {dept}")
    
    while True:
        try:
            choice = int(input(f"Ingrese el número del departamento (1-{len(departamentos)}): "))
            if 1 <= choice <= len(departamentos):
                departamento = departamentos[choice - 1]
                break
            else:
                print("Selección inválida. Por favor, intente de nuevo.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número.")

    # 2. Seleccionar municipio (delegando la consulta al módulo de datos)
    municipios = get_municipios(df, departamento)
    print("\nSeleccione un municipio:")
    for i, muni in enumerate(municipios):
        print(f"{i + 1}. {muni}")

    while True:
        try:
            choice = int(input(f"Ingrese el número del municipio (1-{len(municipios)}): "))
            if 1 <= choice <= len(municipios):
                municipio = municipios[choice - 1]
                break
            else:
                print("Selección inválida. Por favor, intente de nuevo.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número.")

    # 3. Seleccionar cultivo (delegando la consulta al módulo de datos)
    cultivos = get_cultivos(df, departamento, municipio)
    print("\nSeleccione un cultivo:")
    for i, crop in enumerate(cultivos):
        print(f"{i + 1}. {crop}")

    while True:
        try:
            choice = int(input(f"Ingrese el número del cultivo (1-{len(cultivos)}): "))
            if 1 <= choice <= len(cultivos):
                cultivo = cultivos[choice - 1]
                break
            else:
                print("Selección inválida. Por favor, intente de nuevo.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número.")

    # 4. Obtener número de registros
    while True:
        try:
            num_registros = int(input("\nIngrese el número de registros a consultar: "))
            if num_registros > 0:
                break
            else:
                print("Por favor, ingrese un número positivo.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")
            
    return departamento, municipio, cultivo, num_registros

def display_results(df):
    """
    Muestra los resultados en forma de tabla.

    Args:
        df (pandas.DataFrame): El DataFrame con los resultados a mostrar.
    """
    if df is None or df.empty:
        print("No se encontraron datos para los parámetros ingresados.")
    else:
        print("\nResultados de la consulta:")

        # 1) Determinar el ancho disponible de la consola
        term_width = shutil.get_terminal_size((120, 25)).columns

        # Configuración general de visualización
        max_col_width = max(12, min(28, term_width // 6))  # limite superior por columna
        padding_per_col = 3  # separadores, bordes, etc.

        def _chunk_columns(columns: List[str]) -> List[List[str]]:
            """Divide las columnas en grupos que entren en el ancho de la consola."""
            chunks: List[List[str]] = []
            current: List[str] = []
            current_width = 1  # borde izquierdo
            for col in columns:
                # ancho aproximado por columna (encabezado recortado + padding)
                col_w = min(max_col_width, max(len(str(col)), 10)) + padding_per_col
                if current and (current_width + col_w + 1) > term_width:  # +1 borde derecho
                    chunks.append(current)
                    current = [col]
                    current_width = 1 + col_w
                else:
                    current.append(col)
                    current_width += col_w
            if current:
                chunks.append(current)
            return chunks

        def _truncate(text: str, width: int) -> str:
            s = "" if text is None else str(text)
            if len(s) <= width:
                return s
            return s[: max(0, width - 1)] + "…"

        columns = list(df.columns)
        col_groups = _chunk_columns(columns)

        console = Console()

        for i, group in enumerate(col_groups, start=1):
            table = Table(show_lines=False, show_header=True, header_style="bold")
            # Añadir columnas con no-wrap y elipsis
            for col in group:
                header = _truncate(col, max_col_width)
                table.add_column(header, overflow="ellipsis", no_wrap=True, max_width=max_col_width)

            # Añadir filas (recortando valores)
            for _, row in df[group].iterrows():
                values = [
                    _truncate(row[col], max_col_width) for col in group
                ]
                table.add_row(*values)

            subtitle = f"Bloque de columnas {i}/{len(col_groups)}"
            console.rule(subtitle)
            console.print(table)

        if len(col_groups) > 1:
            console.rule("Fin de resultados — columnas divididas para encajar en la consola")
