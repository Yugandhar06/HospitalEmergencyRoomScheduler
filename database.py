import mysql.connector

# -----------------------------
# Database Connection
# -----------------------------
try:

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",      # Change if your MySQL password is different
        database="hospital_db"
    )

    cursor = conn.cursor()

    print("Database Connected Successfully")

except Exception as e:

    print("Database Connection Error")
    print(e)


# -----------------------------
# Save Surgery
# -----------------------------
def save_surgery(data):

    sql = """
    INSERT INTO surgeries
    (
        patient_id,
        duration,
        priority,
        surgeon,
        room_id,
        start_time,
        end_time
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(sql, data)
    conn.commit()


# -----------------------------
# Get All Surgeries
# -----------------------------
def get_surgeries():

    cursor.execute(
        """
        SELECT *
        FROM surgeries
        """
    )

    return cursor.fetchall()


# -----------------------------
# Search Surgery
# -----------------------------
def search_surgery(patient_id):

    sql = """
    SELECT *
    FROM surgeries
    WHERE patient_id=%s
    """

    cursor.execute(sql, (patient_id,))
    return cursor.fetchone()


# -----------------------------
# Update Surgery
# -----------------------------
def update_surgery(data):

    sql = """
    UPDATE surgeries
    SET
        duration=%s,
        priority=%s,
        surgeon=%s,
        room_id=%s,
        start_time=%s,
        end_time=%s
    WHERE patient_id=%s
    """

    cursor.execute(sql, data)
    conn.commit()


# -----------------------------
# Delete Surgery
# -----------------------------
def delete_surgery(patient_id):

    sql = """
    DELETE FROM surgeries
    WHERE patient_id=%s
    """

    cursor.execute(sql, (patient_id,))
    conn.commit()


# -----------------------------
# Total Surgeries
# -----------------------------
def total_surgeries():

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM surgeries
        """
    )

    return cursor.fetchone()[0]


# -----------------------------
# Emergency Cases Count
# -----------------------------
def emergency_count():

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM surgeries
        WHERE priority = 3
        """
    )

    return cursor.fetchone()[0]


# -----------------------------
# Room Utilization
# -----------------------------
def room_utilization():

    cursor.execute(
        """
        SELECT
            room_id,
            SUM(duration)
        FROM surgeries
        GROUP BY room_id
        """
    )

    return cursor.fetchall()


# -----------------------------
# Close Connection
# -----------------------------
def close_connection():

    cursor.close()
    conn.close()


# -----------------------------
# Test
# -----------------------------
if __name__ == "__main__":

    print("\nAll Surgeries:\n")

    rows = get_surgeries()

    if len(rows) == 0:

        print("No surgeries found.")

    else:

        for row in rows:
            print(row)

    print(
        "\nTotal Surgeries:",
        total_surgeries()
    )

    print(
        "Emergency Cases:",
        emergency_count()
    )