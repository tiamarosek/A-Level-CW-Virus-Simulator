# database.py
import sqlite3


def load_viruses(db_path="VirusSimulatorDB.db"):
    """Load virus data from SQLite and return as a dictionary."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM virus")
    viruses = cursor.fetchall()

    virus_dict = {}
    for v in viruses:
        virus_id, name, infection_rate, mortality_rate, immunity_duration, immunity_rate, infection_timer = v
        virus_dict[name] = {
            "infection_rate": infection_rate,
            "mortality_rate": mortality_rate,
            "immunity_duration": immunity_duration,
            "immunity_rate": immunity_rate,
            "infection_timer": infection_timer
        }

    conn.close()
    return virus_dict