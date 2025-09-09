from src.api.data_processing import load_data, process_data
from src.ui.user_interface import get_user_input, display_results

def main():
    """
    Función principal que orquesta la ejecución de la aplicación.
    """
    # Cargar los datos
    file_path = 'resultado_laboratorio_suelo(1).xlsx'
    df = load_data(file_path)

    if df is not None:
        # Obtener la entrada del usuario
        departamento, municipio, cultivo, num_registros = get_user_input(df)
        
        # Procesar los datos
        result_df = process_data(df, departamento, municipio, cultivo, num_registros)

        # Mostrar los resultados
        display_results(result_df)

if __name__ == "__main__":
    main()
