import urllib.parse
import socket
import dj_database_url
import psycopg2

_db_url = "postgresql://postgres:Jahnon1020304050@db.ztpkeqstjyagljjbgdee.supabase.co:5432/postgres"
parsed = urllib.parse.urlparse(_db_url)

ipv4 = socket.gethostbyname(parsed.hostname)
_db_url = _db_url.replace(parsed.hostname, ipv4)

print(f"Connecting to IP: {ipv4}")

options = dj_database_url.parse(_db_url)

try:
    conn = psycopg2.connect(
        dbname=options['NAME'],
        user=options['USER'],
        password=options['PASSWORD'],
        host=options['HOST'],
        port=options['PORT'],
        connect_timeout=5
    )
    print("SUCCESS: SSL connected via IP!")
    conn.close()
except Exception as e:
    print(f"FAILED SSL connection via IP: {e}")
