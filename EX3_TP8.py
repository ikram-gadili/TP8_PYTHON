import csv
from datetime import datetime

class BatchProcessor:
    def __init__(self, csv_file, log_file="journal.log"):
        self.csv_file = csv_file
        self.log_file = log_file

    def __enter__(self):
        try:
            self.f_csv = open(self.csv_file, "r", newline="", encoding="utf-8")
            self.f_log = open(self.log_file, "a", encoding="utf-8")
            self.writer_log("Début du traitement")
            self.reader = csv.reader(self.f_csv)
            return self
        except Exception as e:
            print("Erreur à l’ouverture des fichiers :", e)
            raise

    def process(self):
        try:
            for row in self.reader:
                operation = row[0]
                # traitement simulé
                print("Traitement :", operation)
                self.writer_log(f"Traitement de : {operation}")
        except Exception as e:
            self.writer_log(f"Erreur pendant le traitement : {e}")
            raise

    def writer_log(self, message):
        date = datetime.now()
        self.f_log.write(f"[{date}] {message}\n")

    def __exit__(self, exc_type, exc_val, traceback):
        self.writer_log("Fin du traitement")
        self.f_csv.close()
        self.f_log.close()
        if exc_type:
            print("Exception détectée :", exc_type.__name__, "-", exc_val)
        return False


# Teste

try:
    with BatchProcessor("operations.csv") as batch:
        batch.process()
except Exception as e:
    print("Traitement interrompu :", e)
