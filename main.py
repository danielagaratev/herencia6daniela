from clases.herencia2.cliente import Cliente
from clases.herencia2.empleado import Empleado


def main():
    
    c= Cliente("daniela","Garate","pasaporte" , "oficial", "premium",1458 ) 
    print(c)
    c.generarCodigo()
  
    
    em=Empleado ("daniela","Garate","pasaporte" , "oficial","renta", 10000)
    print(em)
    em.calcularSueldo()
    
    
if __name__=="__main__":
    main()