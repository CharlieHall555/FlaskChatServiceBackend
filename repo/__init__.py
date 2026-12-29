from __future__ import annotations

import os
import mysql.connector
from mysql.connector.abstracts import MySQLConnectionAbstract

from model.User import User


class UserRepo:

    def connect(self):
        return mysql.connector.connect(
            host="maglev.proxy.rlwy.net",
            port=30912,
            user="root",
            password="WyQedaeSfQBLwFyjBdVwPSXMCbiJXLPa",
            database="railway"
        )


    def save(self, user: User):
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO users (username, passwordHash)
                    VALUES (%s, %s)
                    """,
                    (user.username, user.passwordHash)
                )

            connection.commit()

    def update(self , user : User):
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE users SET
                    passwordHash = %s
                    WHERE username = %s
                    """,
                    (user.passwordHash , user.username)
                )

            connection.commit()



    def isUsernameFree(self , username : str) -> bool:
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT COUNT(username)
                    FROM users
                    WHERE username = %s
                    """,
                    [username]
                )

                row = cursor.fetchone()
                if not isinstance(row, tuple) or len(row) != 1:
                    raise RuntimeError("Expected one count row")

                usernameCount = row[0]
                if not isinstance(usernameCount, int):
                    raise TypeError("Expected an integer username count")

                return usernameCount <= 0
            

            connection.commit()