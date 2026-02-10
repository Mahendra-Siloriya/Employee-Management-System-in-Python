from flask import Flask , render_template , request,redirect , url_for
import mysql.connector 

app = Flask(__name__)

db = mysql.connector.connect(
    host='localhost',
    user ='root',
    password = '12345678',
    database= 'emp1'   
)

cur = db.cursor(dictionary=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/store', methods=['GET','POST'])
def store():
    if request.method == "POST":
        try:
            name = request.form['name'] 
            email = request.form['email'] 
            salary = request.form['salary']

            cur.execute("INSERT INTO  users_info (name,email,salary)  VALUES(%s,%s,%s)",(name , email , salary))
            db.commit()
            print("{name}")
            return redirect(url_for('display'))
        except Exception as e:
            return f"Error: {e}"
        
@app.route('/display')
def display():
    try :
        print("hallo kese ho ")
        cur.execute("select * from users_info")
        data = cur.fetchall()

        return render_template("show_data.html",data=data)
    except Exception as e:
        return f"Error:{e}"


@app.route("/remove/<int:id>",methods=['GET'])
def remove(id):
    if request.method == 'GET':
        cur.execute('DELETE FROM users_info WHERE id=%s',(id,))
        db.commit()

        print("delect emp data successfully ")

        return redirect(url_for('display'))

@app.route("/promote/<int:id>")
def promote(id):
    try:
        cur.execute('UPDATE users_info set salary = salary * 1.10 WHERE id=%s',(id,))
        db.commit()

        return redirect(url_for('display'))
    except Exception as e:
        return f"Error: {e}"