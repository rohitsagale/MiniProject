from flask import Flask,render_template,redirect,url_for,request

app = Flask(__name__)

Students = []


@app.route('/',methods=['POST','GET'])
def home():
 if request.method =='POST':
  name = request.form['name']
  email = request.form['email']
  age = request.form['age']
  Students.append({'name':name,'email':email,'age':age})
  return redirect(url_for('All_list'))
 return render_template('add.html')


@app.route('/edit/<index>',methods=['GET','POST'])
def Edit_student(index):
 index = int(index)
 if request.method == 'POST':
  Students[index]['name'] =request.form['name']
  Students[index]['email'] = request.form['email']
  Students[index]['age'] = request.form['age']
  return redirect(url_for('All_list'))
 return render_template('edit.html',Students=Students,index=index)


@app.route('/All')
def All_list():
 print(Students)
 return render_template('All_list.html',Students=Students)




@app.route('/delete/<int:index>')
def delete_student(index):
 Students.pop(index)
 return redirect(url_for('All_list'))

if __name__ == '__main__':
 app.run(debug=True)