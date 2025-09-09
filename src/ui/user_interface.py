def get_user_input(df):
    """
    Obtiene la entrada del usuario de forma interactiva desde la línea de comandos.

    Args:
        df (pandas.DataFrame): El DataFrame con los datos.

    Returns:
        tuple: Una tupla con departamento, municipio, cultivo y número de registros.
    """
    # 1. Seleccionar departamento
    departamentos = sorted(df['Departamento'].unique())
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

    # 2. Seleccionar municipio
    municipios = sorted(df[df['Departamento'] == departamento]['Municipio'].unique())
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

    # 3. Seleccionar cultivo
    cultivos = sorted(df[(df['Departamento'] == departamento) & (df['Municipio'] == municipio)]['Cultivo'].unique())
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
        print(df.to_string(index=False))
