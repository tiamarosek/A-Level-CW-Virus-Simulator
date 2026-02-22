# database.py
import sqlite3


def load_viruses(db_path="VirusSimulatorDB.db"):
    """Load virus data from SQLite and return as a dictionary."""
    conn = sqlite3.connect(db_path) #connect to the DB
    cursor = conn.cursor() #create a cursor to execute SQL queries

    cursor.execute("SELECT * FROM virus")#retrieve all records from virus table
    viruses = cursor.fetchall() #fetches all rows returned and stores them

    virus_dict = {} #empty dictionary to store virus data
    for v in viruses: #iterate through records
        virus_id, name, infection_rate, mortality_rate, immunity_duration, immunity_rate, infection_timer = v
        virus_dict[name] = { #store rel attributes in dict
            "infection_rate": infection_rate,
            "mortality_rate": mortality_rate,
            "immunity_duration": immunity_duration,
            "immunity_rate": immunity_rate,
            "infection_timer": infection_timer
        }

    conn.close() #close DB
    return virus_dict #return dictionary


def insert_test_input(text_value,db_name="VirusSimulatorDB.db"):
    """Insert test input into database."""
    conn = sqlite3.connect(db_name)  # connect to the DB
    cursor = conn.cursor()  # create a cursor to execute SQL queries

    cursor.execute(
        "INSERT INTO testinput (nameofvirus) VALUES (?)",
        (text_value,) #insert value into data base
    )

    conn.commit()
    conn.close()