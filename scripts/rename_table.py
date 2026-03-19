import sqlite3
from pathlib import Path

path = Path(__file__).resolve().parent.parent / 'principal' / 'db.sqlite3'
conn = sqlite3.connect(path)
c = conn.cursor()

try:
    c.execute('ALTER TABLE api_habilidad RENAME TO habilidad;')
    conn.commit()
    print('Renamed table api_habilidad -> habilidad')
except sqlite3.OperationalError as e:
    print('Rename skipped:', e)
finally:
    conn.close()
