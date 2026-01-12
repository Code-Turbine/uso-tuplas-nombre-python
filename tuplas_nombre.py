#*********************************************************
#Como importar la clase namedtuple
#*********************************************************

from collections import namedtuple

#*********************************************************
#Formato para definir una tupla con nombre
#*********************************************************

#namedtuple('Nombre de la Clase', [nombre campo uno, nombre campo dos, nombre campo tres])

#*********************************************************
#Como crear una tupla con nombre
#*********************************************************
print('')
Producto = namedtuple('Producto', ['nombre_producto', 'codigo', 'existencia'])

#Como crear una instancia de la tupla con nombre "Producto"
producto1 = Producto('Tenaza', 'tz09877636', 35)
producto2 = Producto('Taladro', 'tld1287726', 15)
producto3 = Producto('Martillo', 'mtl7783312', 26)

#Como acceder a los datos de una "tupla con nombre" de tipo producto mediante indices
print('Accediendo al valor "Nombre Producto" mediante indices:', producto1[0])
print('Accediendo al valor "Codigo" mediante indices:', producto1[1])
print('Accediendo al valor "Existencia" mediante indices:', producto1[2])

#Como acceder a los datos de una "tupla con nombre" de tipo producto mediante los nombres del atributo
print('Accediendo al valor "Nombre Producto" mediante los nombres del atributo:', producto1.nombre_producto)
print('Accediendo al valor "Codigo" mediante los nombres del atributo:', producto1.codigo)
print('Accediendo al valor "Existencia" mediante los nombres del atributo:', producto1.existencia)

#*********************************************************
#Metodos especiales de una tupla con nombre
#*********************************************************

#Metodo _make
print('')
producto4 = ['Cinta Metrica', 'ctm7726312', 33]
producto_por_metodo_make = Producto._make(producto4)
print('Accediendo al valor "Nombre Producto" mediante los nombres del atributo:', producto_por_metodo_make.nombre_producto)
print('Accediendo al valor "Codigo" mediante los nombres del atributo:', producto_por_metodo_make.codigo)
print('Accediendo al valor "Existencia" mediante los nombres del atributo:', producto_por_metodo_make.existencia)

#Metodo _asdict
print('')
print('Diccionario obtenido a partir de una "tupla con nombre" mediante el metodo "asdict"', producto_por_metodo_make._asdict())

#Metodo _replace
print('')
print('Copia de la Tupla con nombre "producto_por_metodo_make" modificada:', producto_por_metodo_make._replace(nombre_producto='Corta Vidrio'))