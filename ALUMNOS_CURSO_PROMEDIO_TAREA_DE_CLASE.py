"""app de estudiantes con notas"""

"""
clase molde para const objetos similares
atributos datos
metodos acciones o verbos hace el objeto

atributos priv o encapsulamiento 
"""



#class alumuno nombre edad lista notas

  class Alumno:
    def __init__(self, nombre, edad):
        #atributos priv o ecapsulamiento no tiene q tener acceso user
        self._nombre= nombre
        self._edad= edad
        self._notas= []
        
    #notas vacias no sabemos las notas (arreglo notas)
    #get obtiene
    #setter modifica el getter
        
    def get_nombre(self):
        return self._nombre
    
    def get_edad(self):
        return self._edad
    
    #ojo poner los guion _ y el punto .
    
    #poliformismo la funcion notas o aprobado resp dif en cada alumn
    #notas distintas un mismo metodo aprobado desaprobado etc
    #diferentes alumnos metodos iguales
    
    #reutilizar segmentos cod comun a todos los alumnos
    
    
    def get_notas(self):
        return self._notas
    
    #SETTERS
    #q busco y modifico
    
    #ojo los dos puntos al final los def
    def set_nombre(self, nuevo_nombre):
      self._nombre= nuevo_nombre
      
      #creo y agrego nuevas edades con el if> cero
    def set_edad(self, nueva_edad):
      
      if nueva_edad >0:
          self._edad = nueva_edad
      else:
          print('edad invalida')
          
    #METODO DE COMPORTAMIENTO
     
    #METODO PARA AGREGAR NOTA
          
     def agregar_nota(self, nota):
         if 0 <= nota >= 10:
             self.nota.append(nota)
         else:
             print('NOTA fuera de rango')
    
     #MOTODO PARA CALCULAR PROMEDIO
             
     def calcular_promedio(self):
         if len(self._notas) == o:
          return None
        #hacer nada = none
        
         suma = sum(self._notas)
        
         retun promedio
         
     def esta_aprobado(self):
         promedio = self.calcular_promedio()
         if promedio is None:
             retun false
         return promedio >= 6
        
     def mostrar_detalle(self):
         print(f'alumno:{self._nombre}{self._edad} anios')
         print(f'notas:{self.notas}')
               
        promedio = self.calcular_promedio()
               
           if promedio is None:
               print('promedio sin notas cargadas')
               print('estado sin calificar')
               
           else:
               print(f'Promedio: {promedio.2f}')
               
               if self.esta_aprobado():
                 print('esta aprobado')
               else:
                 print('Desaprobado')
               
       #CREO LA CLASE CURSO
        # [ ] VACIO NOSE LA CANTIDAD DE ALUMNOS
               
        class Curso:
               #init con _ _ init _ _ dos guiones
          def __init__(self, nombre_curso):
               self._nombre_curso= nombre_curso
               self._alumnos= []
               
          #append suma     
               
          def agregar_alumno(self, alumno):
               self._alumnos.append(alummno)
               print(f'alumno "{alumno.get_nombre()}" agregado curso')
          
          #METODO AGREGAR ALUMNO
               
          def buscar_alumno_por_nombre(self,nombre):
               
               #in para objetos si esta
               #for es para todo alumno
               for alumno in self._alumnos:
               
               #lower minuscula
                 if alumno.get_nombre().lower() == nombre.lower():
                    retun alumno               
                 retun None 
                 
          #METODOS LISTAR ALUMNO
          
          #len largo una lista
            
          def listar_alumnos(self):
            in len(self._alumnos) == 0:
            retun  
            print(f'\n Alumnos del curso {self._nombre_curso}')
               
           for i, alumno in enumerate(self.alumnos, start = 1):
             print(f'{i}. {alumno.get_nombre()} {alumno.get_edad} anios')
               
          #metodo mostrar detalle del curso 
           
          def mostrar_detalle(self):
            print(f'Alumno {self._nombre} {self._edad} anios')
            print(f'Notas : {self._notas}')
           
            promedio = self._calcular_promedio()
            if promedio is None:
                print("Prom sin notas cargadas")
                print("Estado sin calificar")
            else:
                print(f"Promedio {promedio:.2f}")
                if self.esta_aprobado():
                    print("Esta aprobado")
                else:
                    print("Estado: Desaprobado")
            
            """
            muestra detalles de los amunos todos,
            usando el metodo mostrar_detalle() de cada alumno
            aca se va a reutilizar los metodos 
            """
        
        
          def calcular_prom_general(self):
                
            """
            CALCULA EL PROM GENERAL DEL CURSO
             ES DECIR EL PROMEDIO GRAL DE TODOS LOS ALUMNOS
            """
        
          #FUNCIONES DEL MENU
               
          def mostrar_menu():
            print('1. Agregar alumno')
            print('2. Listar alumnos')
            print('3. Cargar nota')
            print('4. Mostrar detalle del alumno')
            print('5. Mostrar detalle de TODO el curso')
            print('6. Ver promedio general del curso')
            print('7. Salir')
               
               
        #MAIN
               
          def main():
            #crear curso
               
            nombre_curso = input('Ingrese nombre del curso')
            curso = curso(nombre_curso)
               
            opcion = 0
               
            while opcion !=7 :
               mostrar_menu()
               try:
                opcion = int(input('Elegi opcion'))
               except ValueError:
                print('Por favor, ingrese un numero valido')
                continue
               
               
               if opcion == 1:
                nombre = input('Ingrese nombre Alumno')
                try:
                  edad = int(input('ingrese edad'))
                except ValueError
                  print('Edad invalida')
                  continue
               
                nuevo_alumno = Alumno(nombre,edad)
                curso.agregar_alumno(nuevo_alumno)
               
               
               if opcion == 2
                 curso.listar_alumnos()
               
               elif opcion ==3
                 nombre = input('Ingrese el nombre del alumno a ingresar')
                 alumno = curso.buscar_alumno_por_nombre(nombre)
                 #si alumno no esta (None)
                 if alumno is None:
                   print('no se encontro')
                 else:
                  try:
                   nota = float(input('Ingrese la nota de 0 a 10'))
                  except ValueError:
                   print('nota invalida')
                  continue
               
                  alumno.agregar_nota(nota)
                  print('nota agregada correctamente')
               
               elif opcion == 4
                 nombre = input('Nombre del alumno')
                 alumno = curso.buscar_alumno_por_nombre(nombre)
                 if alumno is None:
                   print('no se encontro')
                 else:
                   alumno.mostrar_detalle()
               
               elif opcion == 5:
                 curso.mostrar_detalle_curso()
               
               elif opcion == 6:
                 promedio_general = curso.calcular_promedio_general()
                  if promedio_general is None:
                    print('No se pudo calcular')
                  else:
                    print('El promedio General es ', promedio general)
                  
                  
               elif opcion ==7 :
                  print('Saliendo del programa')
               
               
               
         
         # con este If hago andar el main
           
          if __name__ = main
            main()
               
               
               
          
          
          
          
               
               
               
               
               
               
               
               
               
               
               
               
            
            
            
            
            
            
            
            
            
            
               
           
        
        