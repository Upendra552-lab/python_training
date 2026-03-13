"""
Python for web development
    like
- Developing websites
- Developing APIs
- Developing Microservices
"""

"""
We have many web frameworks in python
like

- flask framework
    https://pypi.org/project/Flask/

- fastapi framework
    https://pypi.org/project/fastapi/

- django framework
    https://pypi.org/project/Django/
"""

"""
Using python web framework, we can develop..

- flask framework (small framework)
    -- Developing websites
    -- Developing APIs
    -- Developing Microservices

- fastapi framework (small framework)
    -- Developing APIs
    -- Developing Microservices

- django framework (Big framework) (MVT -> Model View Template)
    -- Developing websites
    -- Developing APIs
    -- Developing Microservices
"""

"""
Example to understand the term API:

Suppose, we need to provide access to our database with others/public
then how we can provide access to our database with others/public?

One option is, we can create separate credentials with RESTRICTED permissions
and we share with others/public.
    This option is made to use within organization, team etc. So, it is limited.
    This option will not work when it comes to others/public.
"""

"""
We got 2 new ideas for this purpose where we can provide access to our database with others/public.

1) SOAP: Simple Object Access Protocol
2) REST: REpresentational State Transfer

both are called architectures/designs/styles
both tells how we can provide access to our database with others/public.

both tells to introduce one MAIN-DOOR to our application/db
    this MAIN-DOOR is called INTERFACE
    or APPLICATION PROGRAMMING INTERFACE(API)

both tells how to implement such INTERFACE
"""

"""
REST came after SOAP
- REST is easy implement and manage
- REST is popular
"""

"""
How to implement REST architecture using python?
- NO need to implement REST architecture using python
- We have many frameworks which already implemented REST architecture
    including flask, fastapi, django.
- We just need to know how to create REST-API using frameworks like
    flask, fastapi, django. 
"""

"""
We are discussing on flask-framework
"""

"""
About web server:
- flask framework will be having builtin web server
- we can use this builtin web server for DEVELOPMENT purpose only
- we should NOT use builtin web server for PRODUCTION deployment
- Few production servers: https://wsgi.readthedocs.io/en/latest/servers.html
"""

"""
Assume, we are planning to provide COMPLETE-ACCESS/FULL-ACCESS to
our database

COMPLETE-ACCESS/FULL-ACCESS means,
1. providing access to CREATE new record in our database
2. providing access to READ existing record in our database
3. providing access to UPDATE existing record in our database
4. providing access to DELETE existing record in our database
"""

"""
We have global http web standards. In that, one is
http methods: GET, POST, PUT, PATCH, DELETE.

Whenever we are writing code for providing acces to our database,
based on type of acccess we are providing, we need to mention
the method GET, POST, PUT, PATCH, DELETE.

So, 

1. POST:            providing access to CREATE new record in our database

2. GET:             providing access to READ existing record in our database

3. PUT/PATCH:   providing access to UPDATE existing record in our database

                        PUT: if we are providing access to update entire record/row

                        PATCH: (partial update) if we are providing access to update few fields like
                            update only phone number etc

4. DELETE:        providing access to DELETE existing record in our database
"""

"""
In this release, we are planning to develop 3 REST-APIs.

REST-API-1: to provide access to get mytable data
    END POINT (URL): http://127.0.0.1:5000/myrestapi1

REST-API-2: to provide access to get final_report_table data
    END POINT (URL): http://127.0.0.1:5000/myrestapi2

REST-API-3: to provide access to get both mytble and final_report_table data
    END POINT (URL): http://127.0.0.1:5000/myrestapi3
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
# END POINTS: We can access below 3 end points
# ----------------
# http://127.0.0.1:5000/myrestapi1
# http://127.0.0.1:5000/myrestapi2
# http://127.0.0.1:5000/myrestapi3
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