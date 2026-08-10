import os
import shutil
import glob
import pandas as pd
import kagglehub
import psycopg2

DATASET_HANDLE = "psparks/instacart-market-basket-analysis"
DEST_DIR = "/home/sah_dev/Documents/retailx-data-platform/datasets/bases"

POSTGRES_USER = "retailx"
POSTGRES_PASSWORD = "retailx123"
POSTGRES_HOST = "localhost"
POSTGRES_PORT = "5432"
POSTGRES_DB = "retailx"

os.makedirs(DEST_DIR, exist_ok=True)

print(f"Baixando dataset '{DATASET_HANDLE}' do Kaggle...")
download_path = kagglehub.dataset_download(DATASET_HANDLE)

print(f"Copiando arquivos para {DEST_DIR}...")
csv_files = glob.glob(os.path.join(download_path, "**/*.csv"), recursive=True)

copied_files = []
for file in csv_files:
    file_name = os.path.basename(file)
    dest_path = os.path.join(DEST_DIR, file_name)
    shutil.copy2(file, dest_path)
    copied_files.append((file_name, dest_path))

conn = psycopg2.connect(
    dbname=POSTGRES_DB,
    user=POSTGRES_USER,
    password=POSTGRES_PASSWORD,
    host=POSTGRES_HOST,
    port=POSTGRES_PORT
)
cur = conn.cursor()

print("\nIniciando carga otimizada no PostgreSQL via COPY...")

for file_name, file_path in copied_files:
    table_name = os.path.splitext(file_name)[0].lower()
    print(f"Processando {file_name} -> tabela '{table_name}'...")

    df_sample = pd.read_csv(file_path, nrows=100)
    
    df_sample.head(0).to_sql(
        name=table_name,
        con=f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}",
        if_exists="replace",
        index=False
    )

    with open(file_path, 'r', encoding='utf-8') as f:
        copy_query = f"""
            COPY {table_name}
            FROM STDIN
            WITH (FORMAT csv, HEADER true, DELIMITER ',');
        """
        cur.copy_expert(sql=copy_query, file=f)
    
    conn.commit()
    print(f" -> Tabela '{table_name}' carregada com sucesso!")

cur.close()
conn.close()
print("\nProcesso concluído com sucesso!")