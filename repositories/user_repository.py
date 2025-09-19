from db.connection import get_connection

conn = get_connection()  ## for db connection

cur = conn.cursor()


def createUser(
    name,
    department,
    salary,
):

    try:
        cur.execute(
            "INSERT INTO users (name,department,salary) VALUES (%s,%s,%s)",
            (name, department, salary),
        )
        conn.commit()
        return {"name": name, "salary": salary, "department": department}
    except Exception as e:
        print(e)
        raise e
    finally:
        cur.close()
        conn.close()


def readUser(id):
    print(type(id))
    try:
        cur.execute(
            """SELECT * from users
        WHERE id= %s""",
            (id,),
        )

        data = cur.fetchone()
        print(data)
        return {"data": data}

    except Exception as e:
        print(e)
        raise e
    finally:
        cur.close()
        conn.close()


def updateUser(id, name, department, salary):
    try:
        cur.execute(
            """
            UPDATE users
            SET name = %s,
                department = %s,
                salary = %s
            WHERE id = %s
            """,
            (name, department, salary, id),
        )
        conn.commit()

        return {"name": name, "salary": salary, "department": department}
    except Exception as e:
        raise e
    finally:
        cur.close()
        conn.close()


def deleteUser(id):
    try:
        cur.execute("DELETE FROM users WHERE id= (%s)", (id,))
        x = conn.commit()

        if cur.rowcount == 0:
            return {"message": f"No user found with id {id}"}

        return {"message": f"User with id {id} deleted successfully"}
    except Exception as e:
        raise e
    finally:
        cur.close()
        conn.close()
