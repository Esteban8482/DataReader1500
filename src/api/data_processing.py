import pandas as pd

def load_data(file_path):
    """
    Carga los datos desde un archivo Excel y normaliza los nombres de columnas.

    - No descarta columnas basándose en un mapeo desactualizado.
    - Elimina espacios en blanco al inicio/fin de los nombres de columnas.
    - Valida que existan las columnas requeridas por la UI: 'Departamento', 'Municipio', 'Cultivo'.

    Args:
        file_path (str): La ruta al archivo Excel.

    Returns:
        pandas.DataFrame | None: El DataFrame cargado o None si hay error.
    """
    try:
        df = pd.read_excel(file_path)
        # Normalizar nombres de columnas: convertir a string y recortar espacios
        df.columns = [str(c).strip() for c in df.columns]

        # Validar presencia de columnas mínimas necesarias
        required = ['Departamento', 'Municipio', 'Cultivo']
        missing = [c for c in required if c not in df.columns]
        if missing:
            print("Advertencia: Faltan columnas requeridas en el archivo Excel:", missing)
            print("Columnas disponibles:", list(df.columns))
        return df
    except FileNotFoundError:
        print(f"Error: El archivo no se encontró en la ruta: {file_path}")
        return None

def get_departamentos(df: pd.DataFrame) -> list[str]:
    """
    Devuelve la lista de departamentos disponibles en el DataFrame.

    Args:
        df (pandas.DataFrame): El DataFrame con los datos.

    Returns:
        list[str]: Lista ordenada de departamentos únicos.
    """
    if df is None or 'Departamento' not in df.columns:
        return []
    return sorted(df['Departamento'].dropna().astype(str).unique())

def get_municipios(df: pd.DataFrame, departamento: str) -> list[str]:
    """
    Devuelve la lista de municipios disponibles para un departamento dado.

    Args:
        df (pandas.DataFrame): El DataFrame con los datos.
        departamento (str): El departamento seleccionado.

    Returns:
        list[str]: Lista ordenada de municipios únicos.
    """
    if df is None or 'Departamento' not in df.columns or 'Municipio' not in df.columns:
        return []
    mask = df['Departamento'] == departamento
    return sorted(df.loc[mask, 'Municipio'].dropna().astype(str).unique())

def get_cultivos(df: pd.DataFrame, departamento: str, municipio: str) -> list[str]:
    """
    Devuelve la lista de cultivos disponibles para un departamento y municipio dados.

    Args:
        df (pandas.DataFrame): El DataFrame con los datos.
        departamento (str): El departamento seleccionado.
        municipio (str): El municipio seleccionado.

    Returns:
        list[str]: Lista ordenada de cultivos únicos.
    """
    required = {'Departamento', 'Municipio', 'Cultivo'}
    if df is None or not required.issubset(df.columns):
        return []
    mask = (df['Departamento'] == departamento) & (df['Municipio'] == municipio)
    return sorted(df.loc[mask, 'Cultivo'].dropna().astype(str).unique())

def process_data(df, departamento, municipio, cultivo, num_registros):
    """
    Filtra los datos y selecciona las columnas especificadas.

    Args:
        df (pandas.DataFrame): El DataFrame con los datos.
        departamento (str): El departamento a filtrar.
        municipio (str): El municipio a filtrar.
        cultivo (str): El cultivo a filtrar.
        num_registros (int): El número de registros a devolver.

    Returns:
        pandas.DataFrame: Un DataFrame con los registros filtrados y las columnas seleccionadas.
    """
    # Filtrar los datos usando los nuevos nombres de columna
    filtered_df = df[
        (df['Departamento'] == departamento) &
        (df['Municipio'] == municipio) &
        (df['Cultivo'] == cultivo)
    ]

    # Devolver el número de registros solicitados con las columnas deseadas
    return filtered_df.head(num_registros)

