from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QHBoxLayout, QVBoxLayout,QInputDialog, QMessageBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import sys

Texto = "Alpha_0.2.1"
Resultado = "Resultados"
nose = """Hola que paso XD
"""

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Inicio')
        self.move(200, 200)
        self.resize(640, 480)

        self.but = QPushButton("Iniciar")
        self.but2 = QPushButton("Salir")
        self.label = QLabel(Texto)
        self.label.setAlignment(Qt.AlignHCenter)
        self.label2 = QLabel()
        self.label3 = QLabel()
        self.label4 = QLabel()
        self.label5 = QLabel()
        self.label6 = QLabel()
        self.label7 = QLabel()
        self.label8 = QLabel()
        self.label9 = QLabel()
        self.label10 = QLabel()
        self.label11 = QLabel()
        self.label12 = QLabel()
        self.label13 = QLabel()

        self.font = QFont("Arial", 16)
        self.label.setFont(self.font)

        v_line = QVBoxLayout()
        v_line.addWidget(self.label)
        v_line.addWidget(self.label2)
        v_line.addWidget(self.but)
        v_line.addWidget(self.label3)
        v_line.addWidget(self.label4)
        v_line.addWidget(self.label5)
        v_line.addWidget(self.label6)
        v_line.addWidget(self.label7)
        v_line.addWidget(self.label8)
        v_line.addWidget(self.label9)
        v_line.addWidget(self.label10)
        v_line.addWidget(self.label11)
        v_line.addWidget(self.label12)
        v_line.addWidget(self.label13)
        v_line.addWidget(self.but2)
        self.setLayout(v_line) 

        self.but.clicked.connect(self.iniciar)
        self.but2.clicked.connect(self.close)   

    def iniciar(self):
        pred, ok = QtWidgets.QInputDialog.getInt(self, 'Entrada', 'Desea predecir el resultado de una persona? o desea ver los resultados anteriores? (1:Predecir, 2:Ver resultados anteriores))')
        if ok: 
            if pred == 1:
                self.label2.setText(f'Predecir: {pred}')
            elif pred == 2:
                self.label2.setText("Ver resultados anteriores.") 
        else:
            self.label.setText("Operation cancelled.") 
        sx, ok = QtWidgets.QInputDialog.getInt(self, 'Sexo', '1. sexo(1:F, 2:M)')
        if sx == 1 or sx == 2:
            self.label3.setText(f"{sx}")
        else:
            self.label3.setText("Error")
        ft, ok = QtWidgets.QInputDialog.getInt(self, 'Foto', '2. tiene foto(0:No, 1:Si)')
        if ft == 0 or ft == 1:
            self.label4.setText(f"{ft}")
        else:
            self.label4.setText("Error")
        mv, ok = QtWidgets.QInputDialog.getInt(self, 'Movil', '3. tiene movil(0:No, 1:Si)')
        if mv == 0 or mv == 1:
            self.label5.setText(f"{mv}")
        else:
            self.label5.setText("Error")
        Cs, ok = QtWidgets.QInputDialog.getInt(self, 'Seguidores', '4. contador de seguidores(Valor numerico)')
        if Cs != 0:
            self.label6.setText(f"{Cs}")
        else:
            self.label6.setText("Error")
        gd, ok = QtWidgets.QInputDialog.getInt(self, 'Graduacion', '5. graduado(Año)')
        if gd != 0:
            self.label7.setText(f"{gd}")
        else:
            self.label7.setText("Error")
        fe, ok = QtWidgets.QInputDialog.getInt(self, 'Como estudio', '6. formacion educativa(Full-time:0, Distance Learning:1, Part-time:2)')
        if fe == 0 or fe == 1 or fe == 2:
            self.label8.setText(f"{fe}")
        else:
            self.label8.setText("Error")
        rl, ok = QtWidgets.QInputDialog.getInt(self, 'Relacion', '7. relacion(1:soltero, 2:En una relacion, 3:Comprometido, 4:Casado, 5:Es complicado, 6:Buscando, 7:En amor, 8:Actualmente en una relacion, 9:No se sabe)')
        if rl == 0 or rl == 1 or rl == 2 or rl == 3 or rl == 4 or rl == 5 or rl == 6 or rl == 7 or rl == 8 or rl == 9:
            self.label9.setText(f"{rl}")
        else:
            self.label9.setText("Error")
        ee, ok = QtWidgets.QInputDialog.getInt(self, 'Estado Educativo', "8. Estado educativo(Alumnus (Specialist):0, Student (Specialist):1, Student (Bachelor's):2, Alumnus (Bachelor's):3, Alumnus (Master's):4, PhD:5, Student (Master's):6, Undergraduate applicant:7, Candidate of Sciences:8)")
        if ee == 0 or ee == 1 or ee == 2 or ee == 3 or ee == 4 or ee == 5 or ee == 6 or ee == 7 or ee == 8:
            self.label10.setText(f"{ee}")
        else:
            self.label10.setText("Error")
        pv, ok = QtWidgets.QInputDialog.getInt(self, 'Principal Vida', "9. Principal vida(1:Familia y amigos, 2:Carrera y dinero, 3:Entretenimiento, 4:Ciencia y tecnologia, 5:mejorar el mundo, 6:Desarrollo personal, 7:Belleza, 8:fama, 9:no se sabe)")
        if  pv== 0 or pv == 1 or pv == 2 or pv == 3 or pv == 4 or pv == 5 or pv == 6 or pv == 7 or pv == 8 or pv == 9:
            self.label11.setText(f"{pv}")
        else:
            self.label11.setText("Error")
        pg, ok = QtWidgets.QInputDialog.getInt(self, 'Principal gente', "10. Principal gente(1:Inteligencia y creatividad, 2:Amabilidad y honestidad, 3:belleza y salud, 4:Poder y riqueza, 5:Coraje y perseverancia, 6:humor y amor, 7:no se sabe)")
        if  pg == 0 or pg == 1 or pg == 2 or pg == 3 or pg == 4 or pg == 5 or pg == 6 or pg == 7:
            self.label12.setText(f"{pg}")
        else:
            self.label12.setText("Error") 
        To, ok = QtWidgets.QInputDialog.getInt(self, 'Principal gente', "11. Tipo de ocupacion(university:0, work:1)")
        if  To == 0 or To == 1:
            self.label13.setText(f"{To}")
        else:
            self.label13.setText("Error") 
        return pred, sx, ft, mv, Cs, gd, fe, rl, ee, pv, pg, To

class Finalwindow(QWidget):
    def __init__(self, data):
        super().__init__()
        self.data = data

        self.setWindowTitle('Segunda Pantalla')
        self.move(200, 200)
        self.resize(640, 480)

        self.label1 = QLabel(Resultado)
        self.label3 = QLabel()
        self.label1.setAlignment(Qt.AlignHCenter)
        self.label3.setAlignment(Qt.AlignVCenter)

        self.font = QFont("Arial", 18)
        self.label1.setFont(self.font)

        layout = QVBoxLayout()
        layout.addWidget(self.label1)
        layout.addWidget(self.label3)
        self.setLayout(layout)

    def XD(self):
        if self.data == "[1]":
            self.label3.setText(f"Probando: {self.data}") 
        else:
            self.label3.setText(f"Probando: {self.data}")