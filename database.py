import sqlite3
from datetime import datetime



DB_NAME = "campaigns.db"




def create_table():


    conn = sqlite3.connect(DB_NAME)


    cursor = conn.cursor()



    cursor.execute(
        """

        CREATE TABLE IF NOT EXISTS campaigns (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            business_name TEXT,

            business_type TEXT,

            audience TEXT,

            goal TEXT,

            task TEXT,

            response TEXT,

            created_at TEXT

        )

        """
    )



    conn.commit()


    conn.close()







def save_campaign(

        business_name,

        business_type,

        audience,

        goal,

        task,

        response

):


    conn = sqlite3.connect(DB_NAME)


    cursor = conn.cursor()



    cursor.execute(

        """

        INSERT INTO campaigns

        (

        business_name,

        business_type,

        audience,

        goal,

        task,

        response,

        created_at

        )

        VALUES (?,?,?,?,?,?,?)

        """,

        (

        business_name,

        business_type,

        audience,

        goal,

        task,

        response,

        datetime.now().strftime("%d-%m-%Y %H:%M")

        )

    )



    conn.commit()


    conn.close()






def get_campaigns():


    conn = sqlite3.connect(DB_NAME)


    cursor = conn.cursor()



    cursor.execute(

        """

        SELECT * FROM campaigns

        ORDER BY id DESC

        """

    )



    data = cursor.fetchall()



    conn.close()



    return data


def get_campaign_by_id(campaign_id):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT *

        FROM campaigns

        WHERE id = ?

        """,

        (campaign_id,)

    )

    data = cursor.fetchone()

    conn.close()

    return data


def delete_campaign(campaign_id):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute(

        """

        DELETE FROM campaigns

        WHERE id = ?

        """,

        (campaign_id,)

    )


    conn.commit()

    conn.close()