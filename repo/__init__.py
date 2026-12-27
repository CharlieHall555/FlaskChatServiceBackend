import mysql.connector
from mysql.connector.abstracts import MySQLConnectionAbstract

import os
import mysql.connector
from mysql.connector.abstracts import MySQLConnectionAbstract


class UserRepo:

    def connect(self) -> MySQLConnectionAbstract:
        return mysql.connector.connect(
            host="maglev.proxy.rlwy.net",
            port=30912,
            user="root",
            password=os.environ["MYSQL_PASSWORD"],
            database="railway"
        )


