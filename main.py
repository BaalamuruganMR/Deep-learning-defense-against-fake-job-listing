from flask import Flask
from flask import Flask, render_template, Response, redirect, request, session, abort, url_for

import os
import time
import datetime
from random import randint
import cv2
import PIL.Image
from PIL import Image
import img2pdf

import imagehash
from flask import send_file
from werkzeug.utils import secure_filename
import pandas as pd
import numpy as np
import docx2txt
import shutil
import subprocess
import cv2
import PIL.Image
from PIL import Image
#from xgboost import XGBRegressor
import gensim
#word to pdf
import aspose.words as aw

import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  passwd="",
  charset="utf8",
  database="fake_job"
)
app = Flask(__name__)
##session key
app.secret_key = 'abcdef'
#######
UPLOAD_FOLDER = 'upload'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
#####

@app.route('/',methods=['POST','GET'])
def index():
    act=""
    msg=""

    #now1 = datetime.datetime.now()
    #rtime=now1.strftime("%H:%M")
    #print(rtime)

    return render_template('web/index.html',msg=msg,act=act)

@app.route('/login_admin', methods=['GET', 'POST'])
def login_admin():
    msg=""
    
    if request.method=='POST':
        uname=request.form['uname']
        pwd=request.form['pass']
        cursor = mydb.cursor()
        cursor.execute('SELECT * FROM vh_admin WHERE username = %s AND password = %s', (uname, pwd))
        account = cursor.fetchone()
        if account:
            session['username'] = uname
            return redirect(url_for('process'))
        else:
            msg = 'Incorrect username/password!'

            
    return render_template('login_admin.html',msg=msg)

@app.route('/jobseek_reg', methods=['GET', 'POST'])
def jobseek_reg():

    msg=""

    if request.method=='POST':
        name=request.form['name']
        address=request.form['address']
        email=request.form['email']
        mobile=request.form['mobile']
        username=request.form['username']
        password=request.form['password']
        
        mycursor = mydb.cursor()
        mycursor.execute("SELECT max(id)+1 FROM vh_jobseeker")
        maxid = mycursor.fetchone()[0]
        if maxid is None:
            maxid=1
        vid=str(maxid)
        sql = "INSERT INTO vh_jobseeker(id,name,address,email,mobile,username,password) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        val = (maxid,name,address,email,mobile,username,password)
        
        mycursor.execute(sql, val)
        mydb.commit() 

        msg="success"
    
    
    
    return render_template('jobseek_reg.html',msg=msg)

@app.route('/jobseek_log', methods=['GET', 'POST'])
def jobseek_log():
    msg=""
    
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        cursor = mydb.cursor()
        cursor.execute('SELECT * FROM vh_jobseeker WHERE username = %s AND password = %s', (username, password))
        account = cursor.fetchone()
        if account:
            session['username'] = username
            msg="success"
        else:
            msg = 'fail'

            
    return render_template('jobseek_log.html',msg=msg)



@app.route('/process', methods=['GET', 'POST'])
def process():
    msg=""

    df=pd.read_csv('static/dataset.csv')
    df.head()
        
    return render_template('process.html',msg=msg)



@app.route('/process1', methods=['GET', 'POST'])
def process1():
    msg=""
    data=[]
    df=pd.read_csv('static/dataset.csv')
    dat=df.head(1100)

    for ss in dat.values:
        data.append(ss)
    
    return render_template('process1.html',data=data)

@app.route('/process2', methods=['GET', 'POST'])
def process2():
    msg=""
    mem=0
    cnt=0
    cols=0
    filename = 'static/dataset.csv'
    data1 = pd.read_csv(filename, header=0)
    data2 = list(data1.values.flatten())
    cname=[]
    data=[]
    dtype=[]
    dtt=[]
    nv=[]
    i=0
    
    sd=len(data1)
    rows=len(data1.values)
    
    #print(data1.columns)
    col=data1.columns
    #print(data1[0])
    for ss in data1.values:
        cnt=len(ss)
        

    i=0
    while i<cnt:
        j=0
        x=0
        for rr in data1.values:
            dt=type(rr[i])
            if rr[i]!="":
                x+=1
            
            j+=1
        dtt.append(dt)
        nv.append(str(x))
        
        i+=1

    arr1=np.array(col)
    arr2=np.array(nv)
    data3=np.vstack((arr1, arr2))


    arr3=np.array(data3)
    arr4=np.array(dtt)
    
    data=np.vstack((arr3, arr4))
   
    print(data)
    cols=cnt
    mem=float(rows)*0.75

    return render_template('process2.html',data=data, msg=msg, rows=rows, cols=cols, dtype=dtype, mem=mem)


    

@app.route('/process3', methods=['GET', 'POST'])
def process3():
    msg=""
    data=[]
    df=pd.read_csv('static/dataset.csv')
    dat=df.head(1100)

    for ss in dat.values:
        data.append(ss)
    
    return render_template('process3.html',data=data)

@app.route('/process4', methods=['GET', 'POST'])
def process4():

    
    return render_template('process4.html')


@app.route('/add_vacancy',methods=['POST','GET'])
def add_vacancy():
    msg=""
    uname=""
    act=request.args.get("act");
    vid=request.args.get("vid")
    if 'username' in session:
        uname = session['username']
    mycursor = mydb.cursor()

    #ff=open("static/upload/R1resume_001.docx","r")
    #fdata=ff.read()
    #ff.close()
    #print(fdata.decode(''))

    mycursor.execute("SELECT * FROM vh_job_provider_register where hr_id=%s",(uname,))
    data1 = mycursor.fetchone()
    

    if request.method=='POST':
        job_title=request.form['job_title']
        location=request.form['location']
        dept=request.form['dept']
        salary=float(request.form['salary'])
        company=request.form['company']
        description=request.form['description']
        requirement=request.form['requirement']
        logo=int(request.form['logo'])
        
        question=request.form['question']
        emp_type=request.form['emp_type']
        exp=request.form['exp']
        education=request.form['education']

        if emp_type.lower() == "fresher" and salary > 800000:
            status = 1
        
        
            mycursor.execute("SELECT max(id)+1 FROM vh_vacancy")
            maxid = mycursor.fetchone()[0]
            if maxid is None:
                maxid=1
            vid=str(maxid)
            sql = "INSERT INTO vh_vacancy(id,job_title,location,dept,salary,company,description,requirement,logo,question,emp_type,exp,education, status, username) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            val = (maxid,job_title,location,dept,salary,company,description,requirement,logo,question,emp_type,exp,education, status, uname)
        
            mycursor.execute(sql, val)
            mydb.commit()
            msg="success"

        else:
            status = 0

            mycursor.execute("SELECT max(id)+1 FROM vh_vacancy")
            maxid = mycursor.fetchone()[0]
            if maxid is None:
                maxid=1
            vid=str(maxid)
            sql = "INSERT INTO vh_vacancy(id,job_title,location,dept,salary,company,description,requirement,logo,question,emp_type,exp,education, status, username) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            val = (maxid,job_title,location,dept,salary,company,description,requirement,logo,question,emp_type,exp,education, status, uname)
        
            mycursor.execute(sql, val)
            mydb.commit()
            msg="success"

    
    mycursor.execute("SELECT * FROM vh_vacancy where username=%s order by id desc",(uname,))
    data = mycursor.fetchall()

    if act=="del":
        did=request.args.get("did")
        mycursor.execute("delete from vh_vacancy where id=%s",(did,))
        mydb.commit()
        return redirect(url_for('add_vacancy'))
    
    return render_template('add_vacancy.html',msg=msg,act=act,data=data,vid=vid,data1=data1)

@app.route('/admin',methods=['POST','GET'])
def admin():
    msg=""
    email=""
    mess=""
    act=request.args.get("act")
    uname=""
    data=[]
   
    s1=""
    s2=""

    if 'username' in session:
        uname = session['username']
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM vh_job_provider_register")
    data = mycursor.fetchall()

    if act=="yes":
        cid=request.args.get("cid")
        mycursor.execute("SELECT * FROM vh_job_provider_register where id=%s",(cid,))
        ds = mycursor.fetchone()
        email=ds[6]
        name=ds[1]
        company=ds[2]
        mess="Dear "+name+", Company:"+company+" has Approved for accessing Virtual HR Web App"
        
        mycursor.execute("update vh_job_provider_register set approved_status=1 where id=%s",(cid,))
        mydb.commit()
        msg="ok"

    return render_template('admin.html',msg=msg,act=act,data=data,email=email,mess=mess)



@app.route('/login_company', methods=['GET', 'POST'])
def login_company():
    msg=""
    
    if request.method=='POST':
        uname=request.form['uname']
        pwd=request.form['pass']
        cursor = mydb.cursor()
        cursor.execute('SELECT * FROM vh_job_provider_register WHERE hr_id = %s AND password = %s AND approved_status=1', (uname, pwd))
        account = cursor.fetchone()
        if account:
            session['username'] = uname
            return redirect(url_for('add_vacancy'))
        else:
            msg = 'Incorrect username/password! or Not Approved'
    return render_template('login_company.html',msg=msg)


prohibited_words = ['investment', 'No Experience Required', 'Immediate Start', 'Urgent Hiring', '@gmail.com', 'Without Interview']

@app.route('/view',methods=['POST','GET'])
def view():

    
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM vh_vacancy")
    data1 = mycursor.fetchall()

    # Check if description matches with any username in vh_qualification
    cursor = mydb.cursor()
    blocked_posts = []
    for rs in data1:
        # Check if any prohibited word is present in the description
        description = rs[5].lower()  # Convert description to lowercase for case-insensitive comparison
        if any(word in description for word in prohibited_words):
            blocked_posts.append(rs)

    return render_template('view.html', vh_vacancy=data1, blocked_posts=blocked_posts)



@app.route('/pc_home',methods=['POST','GET'])
def pc_home():
    msg=""
    uname=""
    act=""
    st=""
    mess=""
    email=""
    data1=[]

    if 'username' in session:
        uname = session['username']
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM vh_placement where staff_id=%s",(uname, ))
    data1 = mycursor.fetchone()

    mycursor.execute("SELECT * FROM vh_job_provider_register")
    data = mycursor.fetchall()


    mycursor.execute("SELECT max(id)+1 FROM vh_job_provider_register")
    maxid = mycursor.fetchone()[0]
    if maxid is None:
        maxid=1

    
    v1=str(maxid)
    val=v1.zfill(3)
    hr_id="R"+val

    
    if request.method=='POST':
        company_name=request.form['company_name']
        hr_name=request.form['hr_name']
        services=request.form['services']
        
        mobile=request.form['mobile']
        email=request.form['email']
        location=request.form['location']
        
      
        now = datetime.datetime.now()
        rdate=now.strftime("%d-%m-%Y")
        mycursor = mydb.cursor()

        

        mycursor.execute("SELECT count(*) FROM vh_job_provider_register where hr_id=%s order by id desc",(hr_id, ))
        cnt = mycursor.fetchone()[0]
        if cnt==0:
            

            #rn=randint(100,999)
            #p1=mobile[7:10]
            na=hr_name[0:3]
            
            pass1=na+"@123"

            link="http://localhost:5000/login_company"
            
            sql = "INSERT INTO vh_job_provider_register(id,hr_name,company_name,services,location,mobile, email, hr_id,password,approved_status,register_date,placement) VALUES (%s, %s, %s, %s, %s, %s, %s, %s,%s,%s,%s,%s)"
            val = (maxid,hr_name,company_name,services,location,mobile,email,hr_id,pass1,'1',rdate,uname)
            print(sql)
            mycursor.execute(sql, val)
            mydb.commit()            
    

            mess="Dear "+hr_name+", Company:"+company_name+", Recruiter ID:"+hr_id+", Paasword: "+pass1+", Link: "+link
            msg='success'

            #xgboost
            #if mycursor.rowcount==1:
            #    result="Registered Success"
            
        else:
            msg="fail"
    

    return render_template('pc_home.html',msg=msg,act=act,data1=data1,data=data,hr_id=hr_id,mess=mess,email=email)



############################################################################################3

def CNN():

    #path = "C://users//me//data"
    #os.chdir(path)

    df_train = pd.read_csv
    df_test = pd.read_csv

    keys = ['pixel.'+str(i) for i in range(1,785)]

    X_train = df_train[keys].get_values().T
    X_train = X_train.reshape((1200,28,28,1))
    y_train = df_train['label'].get_values().reshape((1200,1))
    #y_train = y_train.reshape((28,28,1,1200))



    data = mx.symbol.Variable('data')

    # First conv layer
    conv1 = mx.symbol.Convolution(data=data, kernel=(5,5), num_filter=20)
    tanh1 = mx.symbol.Activation(data=conv1, act_type="tanh")
    pool1 = mx.symbol.Pooling(data=tanh1, pool_type="max",
                              kernel=(2,2), stride=(2,2))

    # Second conv layer
    conv2 = mx.symbol.Convolution(data=pool1, kernel=(5,5), num_filter=50)
    tanh2 = mx.symbol.Activation(data=conv2, act_type="tanh")
    pool2 = mx.symbol.Pooling(data=tanh2, pool_type="max",
                              kernel=(2,2), stride=(2,2))

    # First fully connected
    flatten = mx.symbol.Flatten(data=pool2)
    fc1 = mx.symbol.FullyConnected(data=flatten, num_hidden=500)
    tanh3 = mx.symbol.Activation(data=fc1, act_type="tanh")
    # second fullc
    fc2 = mx.symbol.FullyConnected(data=tanh3, num_hidden=10)
    # loss
    lenet = mx.symbol.SoftmaxOutput(data=fc2, name='softmax')                              

    device = mx.gpu()                              

    model = mx.model.FeedForward.create(lenet,
                                    X = X_train,
                                    y = y_train,
                                    ctx = device,
                                    num_epoch = 30)





@app.route('/logout')
def logout():
    # remove the username from the session if it is there
    #session.pop('username', None)
    return redirect(url_for('index'))


if __name__ == "__main__":
    app.secret_key = os.urandom(12)
    app.run(debug=True,host='0.0.0.0', port=5000)
