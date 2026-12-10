import configparser
import mysql.connector


class Conexion:
    def __init__(self):
        config = configparser.ConfigParser()
        config.read("config.ini", encoding="utf-8")
        db = config["mysql"]

        self.conexion = mysql.connector.connect(
            host=db["host"],
            port=int(db["port"]),
            database=db["database"],
            user=db["user"],
            password=db["password"],
            use_pure=True,
        )