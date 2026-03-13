"""
In this release, we are planning to develop 4 REST-APIs.

REST-API-1: to provide access to get mytable data
    END POINT (URL): http://127.0.0.1:5000/myrestapi1

REST-API-2: to provide access to get final_report_table data
    END POINT (URL): http://127.0.0.1:5000/myrestapi2

REST-API-3: to provide access to get both mytble and final_report_table data
    END POINT (URL): http://127.0.0.1:5000/myrestapi3

REST-API-4: to add new record to mytable
    END POINT (URL): http://127.0.0.1:5000/myrestapi4
"""

# ----------------
# Create App
# ----------------
import flask

my_rest_api_app = flask.Flask("MyRestAPI")


#############################

# ----------------
# END POINT -1: http://127.0.0.1:5000/myrestapi1, Here /myrestapi1 mapped to route(/myrestapi1)
# ----------------
@my_rest_api_app.route("/myrestapi1", methods=["GET"])
def myrestapi1_function():
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.db")
    my_db_cursor = my_db_connection.cursor()
    my_db_cursor.execute("select * from mytable")
    my_db_result = my_db_cursor.fetchall()
    my_db_connection.close()
    return flask.jsonify(my_db_result)


#############################


# ----------------
# END POINT -2: http://127.0.0.1:5000/myrestapi2, Here /myrestapi2 mapped to route(/myrestapi2)
# ----------------
@my_rest_api_app.route("/myrestapi2", methods=["GET"])
def myrestapi2_function():
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.db")
    my_db_cursor = my_db_connection.cursor()
    my_db_cursor.execute("select * from final_report_table")
    my_db_result = my_db_cursor.fetchall()
    my_db_connection.close()
    return flask.jsonify(my_db_result)


#############################


# ----------------
# END POINT -3: http://127.0.0.1:5000/myrestapi3, Here /myrestapi3 mapped to route(/myrestapi3)
# ----------------
@my_rest_api_app.route("/myrestapi3", methods=["GET"])
def myrestapi3_function():
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.db")
    my_db_cursor = my_db_connection.cursor()

    my_db_cursor.execute("select * from mytable")
    my_db_result_1 = my_db_cursor.fetchall()

    my_db_cursor.execute("select * from final_report_table")
    my_db_result_2 = my_db_cursor.fetchall()

    master_data = {"my_table_data": my_db_result_1, "final_report_table_data": my_db_result_2}

    my_db_connection.close()
    return flask.jsonify(master_data)


#############################

# ----------------
# END POINT -4: http://127.0.0.1:5000/myrestapi4, Here /myrestapi4 mapped to route(/myrestapi4)
# ----------------
@my_rest_api_app.route("/myrestapi4", methods=["POST"])
def myrestapi4_function():
    """
    Our Plan:
    Task-1: Receive new record sent by end user
        Like: {"IP": "172.16.31.10", "DATE": "13/Mar/2026", "URL":"www.mywebsite.com"}
    Task-2: Check whether IP is already exists in database
    Task-3: Add new record to mytable
    """
    # ----------------
    # Task-1: Receive new record sent by end user
    # ----------------
    new_record = flask.request.get_json()
    # new_record is like {"IP": "172.16.31.10", "DATE": "13/Mar/2026", "URL":"www.mywebsite.com"}
    ip = new_record["IP"]
    dt = new_record["DATE"]
    url = new_record["URL"]
    #############################

    # ----------------
    # Task-2: Check whether IP is already exists in database
    # ----------------
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.db")
    my_db_cursor = my_db_connection.cursor()
    my_query = f"select * from mytable where IP = '{ip}'"
    my_db_cursor.execute(my_query)
    one_record = my_db_cursor.fetchone()  # returns 'None' if no record found
    if one_record is None:  # None means, no record present in database
        my_query = f"insert into mytable values('{ip}', '{dt}', '{url}')"
        my_db_cursor.execute(my_query)
        my_db_connection.commit()
        my_db_connection.close()
        return flask.jsonify("New record added to mytable")
    else:
        my_db_connection.close()
        return flask.jsonify("Record already exists")

    # Other Option: SELECT COUNT(*) FROM mytable WHERE IP = '123.123.123.123'
    #############################


#############################

# ----------------
# END POINTS: We can access below 4 end points
# ----------------
# http://127.0.0.1:5000/myrestapi1
# http://127.0.0.1:5000/myrestapi2
# http://127.0.0.1:5000/myrestapi3
# http://127.0.0.1:5000/myrestapi4
#############################

# ----------------
# Run builtin server
# ----------------
my_rest_api_app.run()
#
# my_rest_api_app.run(host="127.0.0.1", port=5000)
#
# Default URL: http://127.0.0.0.1:5000
#############################