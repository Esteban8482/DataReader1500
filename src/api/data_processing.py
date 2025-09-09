import pandas as pd

# Cache global de datos para evitar pasar el DataFrame entre capas
_DATA: pd.DataFrame | None = None

def load_data(file_path):
    """
    Carga los datos desde un archivo Excel y normaliza los nombres de columnas.

    Args:
        file_path (str): La ruta al archivo Excel.

    Returns:
        pandas.DataFrame | None: El DataFrame cargado o None si hay error.
    """
    global _DATA
    
    try:
        df = pd.read_excel(file_path)
        
        # Normalizar nombres de columnas
        df.columns = [str(c).strip() for c in df.columns]
        _DATA = df
        
        return df
    except FileNotFoundError:
        print(f"Error: El archivo no se encontró en la ruta: {file_path}")
        return None

def get_departamentos() -> list[str]:
    """
    Devuelve la lista de departamentos disponibles usando el caché global.

    Returns:
        list[str]: Lista ordenada de departamentos únicos.
    """
    df = _DATA
    if df is None:
        return []
    return sorted(df['Departamento'].dropna().astype(str).unique())

def get_municipios(departamento: str) -> list[str]:
    """
    Devuelve la lista de municipios disponibles para un departamento dado usando el caché global.

    Args:
        departamento (str): El departamento seleccionado.

    Returns:
        list[str]: Lista ordenada de municipios únicos.
    """
    df = _DATA
    if not departamento or df is None:
        return []
    mask = df['Departamento'] == departamento
    return sorted(df.loc[mask, 'Municipio'].dropna().astype(str).unique())

def get_cultivos(departamento: str, municipio: str) -> list[str]:
    """
    Devuelve la lista de cultivos disponibles para un departamento y municipio dados usando el caché global.

    Args:
        departamento (str): El departamento seleccionado.
        municipio (str): El municipio seleccionado.

    Returns:
        list[str]: Lista ordenada de cultivos únicos.
    """
    df = _DATA
    if not departamento or not municipio or df is None:
        return []
    mask = (df['Departamento'] == departamento) & (df['Municipio'] == municipio)
    return sorted(df.loc[mask, 'Cultivo'].dropna().astype(str).unique())

def process_data(departamento: str, municipio: str, cultivo: str, num_registros: int) -> pd.DataFrame:
    """
    Filtra los datos usando el caché global.

    Args:
        departamento (str): El departamento a filtrar.
        municipio (str): El municipio a filtrar.
        cultivo (str): El cultivo a filtrar.
        num_registros (int): El número de registros a devolver.

    Returns:
        pandas.DataFrame: Un DataFrame con los registros filtrados.
    """
    df = _DATA
    if df is None:
        return pd.DataFrame()

    filtered_df = df[
        (df['Departamento'] == departamento) &
        (df['Municipio'] == municipio) &
        (df['Cultivo'] == cultivo)
    ]

    return filtered_df.head(num_registros)

