from src.api.data_processing import load_data, process_data
from src.ui.user_interface import get_user_input, display_results

def main():
    file_path = 'resultado_laboratorio_suelo(1).xlsx'
    df = load_data(file_path)

    if df is not None:
        departamento, municipio, cultivo, num_registros = get_user_input()

        result_df = process_data(departamento, municipio, cultivo, num_registros)

        display_results(result_df)

if __name__ == "__main__":
    main()
