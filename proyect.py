import pandas as pd 

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score

from PyQt5.QtWidgets import QApplication
from visual import MyWindow, Finalwindow
import sys

app = QApplication(sys.argv)
df=pd.read_csv('train.csv')
df2=pd.read_csv('test.csv')
ID= df2['id']

df.drop(['id','bdate','last_seen',
    'city','occupation_name',
    'career_start','career_end',
    'langs',], axis=1, inplace= True)

df['education_form'].fillna('Full-time', inplace= True)
df['occupation_type'].fillna('university', inplace = True)

def quaso(data):
    if data=='False':
        return int(9)
    else:
        return int(data)

def papus(data):
    if data=='False':
        return int(7) 
    else:
        return int(data)

df['life_main'] = df['life_main'].apply(quaso)
df['people_main'] = df['people_main'].apply(papus)

def change_educ(data):
    if data == 'Full-time':
        return 0
    elif data == 'Distance Learning':
        return 1
    elif data == 'Part-time':
        return 2

def change_ocup(data):
    if data == 'university':
        return 0
    elif data == 'work':
        return 1

def change_stat(data):
    if data == 'Alumnus (Specialist)':
        return 0
    elif data == 'Student (Specialist)':
        return 1
    elif data == "Student (Bachelor's)":
        return 2
    elif data == "Alumnus (Bachelor's)":
        return 3
    elif data == "Alumnus (Master's)":
        return 4
    elif data == "PhD":
        return 5 
    elif data == "Student (Master's)":
        return 6
    elif data == "Undergraduate applicant":
        return 7
    elif data == "Candidate of Sciences":
        return 8

df['education_form'] = df['education_form'].apply(change_educ)
df['occupation_type'] = df['occupation_type'].apply(change_ocup)
df['education_status'] = df['education_status'].apply(change_stat)

##############################################################################################

df2.drop(['id','bdate','last_seen',
    'city','occupation_name',
    'career_start','career_end',
    'langs',], axis=1, inplace= True)

df2['education_form'].fillna('Full-time', inplace= True)
df2['occupation_type'].fillna('university', inplace = True)

df2['has_mobile'] = df2['has_mobile'].apply(int)
df2['followers_count'] = df2['followers_count'].apply(int)
df2['graduation'] = df2['graduation'].apply(int)
df2['relation'] = df2['relation'].apply(int)

def quaso(data):
    if data=='False':
        return int(9)
    else:
        return int(data)

def papus(data):
    if data=='False':
        return int(7) 
    else:
        return int(data)

df2['life_main'] = df2['life_main'].apply(quaso)
df2['people_main'] = df2['people_main'].apply(papus)

def change_educ(data):
    if data == 'Full-time':
        return 0
    elif data == 'Distance Learning':
        return 1
    elif data == 'Part-time':
        return 2

def change_ocup(data):
    if data == 'university':
        return 0
    elif data == 'work':
        return 1

def change_stat(data):
    if data == 'Alumnus (Specialist)':
        return 0
    elif data == 'Student (Specialist)':
        return 1
    elif data == "Student (Bachelor's)":
        return 2
    elif data == "Alumnus (Bachelor's)":
        return 3
    elif data == "Alumnus (Master's)":
        return 4
    elif data == "PhD":
        return 5 
    elif data == "Student (Master's)":
        return 6
    elif data == "Undergraduate applicant":
        return 7
    elif data == "Candidate of Sciences":
        return 8

df2['education_form'] = df2['education_form'].apply(change_educ)
df2['occupation_type'] = df2['occupation_type'].apply(change_ocup)
df2['education_status'] = df2['education_status'].apply(change_stat)

# if __name__ == '__main__':
window = MyWindow()
a = window.iniciar()
window.show()
app.exec_()

comparacion = []

if a[0] == 1:
    print("Pongan los valores correctos para predecir el resultado")
    sexo = a[1]
    tiene_foto= a[2]
    tiene_movil = a[3]
    contador_seguidores = a[4]
    graduado = a[5]
    formacion_educativa = a[6]
    relacion = a[7]
    estado_educativo = a[8]
    principal_vida = a[9]
    principal_gente = a[10]
    tipo_ocupacion = a[11]
    comparacion.append(sexo)
    comparacion.append(tiene_foto)
    comparacion.append(tiene_movil)
    comparacion.append(contador_seguidores)   
    comparacion.append(graduado)
    comparacion.append(formacion_educativa)
    comparacion.append(relacion)
    comparacion.append(estado_educativo)
    comparacion.append(principal_vida)
    comparacion.append(principal_gente)
    comparacion.append(tipo_ocupacion)

    # No Borrar es importante XD #################################################################

    x_train= df.drop('result', axis= 1)
    y_train= df['result']
    x_test = df2

    sc = StandardScaler()
    x_train = sc.fit_transform(x_train)
    x_test = sc.transform(x_test)
    com = sc.transform([comparacion])

    classifier = KNeighborsClassifier(n_neighbors= 17)
    classifier.fit(x_train,y_train)

    y_pred = classifier.predict(x_test)
    the_pred = classifier.predict(com)

    result = pd.DataFrame({'id':ID, 'result':y_pred})
    result.to_csv('pablo.csv', index = False)
elif a[0] == 2:
    # Termina la base de datos
    # No logre terminar las base de datos XD
    print("Esta parte no esta lista por falta de tiempo")
else:
    print("Nada")

print(the_pred)

end = Finalwindow(str(the_pred))
end.XD()
end.show()
app.exec_()
