import mysql.connector 

#db connection details
def get_db_connection():
    
    connection = mysql.connector.connect(
        
        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "3A96j5FxDN2AcU7.root",
        password = "sfzDxlfTP9MxWGHu",
        database = "student_task_manager",
        port = 4000
    );
    
    return connection