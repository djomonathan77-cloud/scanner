from concurrent.futures import ThreadPoolExecutor
import argparse
import ipaddress
import socket
from STYLE import style

parse  = argparse.ArgumentParser(description="Obtenir l'état des ports d'un hôte actif sur un réseau local")

parse.add_argument("-i" , "--ip" , help="L'IP de l'hôte distant" , type=str , required=True)

parse.add_argument("-p" , "--port" , help="Le nombre de ports à scanner !" , default=100 , type=int)

parse.add_argument("-t" , "--thread" , help="Le nombre d'ouviers" , type=int , default=25)

arguments = parse.parse_args()

ip = str(arguments.ip)

nombre_ports = arguments.port

ouvriers = arguments.thread


def scan_1_port(port:int) -> str|None:

        if not isinstance(ip , str):

                raise TypeError("L'ip doit etre sous forme de chaîne de caractere")

        if not isinstance(port , int):

                raise TypeError("Le port doit etre un nombre positif !")
                
        if port < 0 or port > 65535:

                raise OverflowError("Les port vont de 0 à 65535")

        else:
        
                with socket.socket(socket.AF_INET , socket.SOCK_STREAM) as scan:

                        scan.settimeout(0.5)

                        if scan.connect_ex((ip , port)) == 0:
                                
                                try :

                                        service = socket.getservbyport(port , "tcp")

                                except OSError:

                                        service = "Inconnu"

                                return port , service 

                        return None 

def main(nombre_ports: int , ouvriers: int) -> str|None:

        try:

                ipaddress.IPv4Address(ip)

        except ipaddress.AddressValueError:

                raise ipaddress.AddressValueError("IP invalide !")

        if not isinstance(nombre_ports , int):

                raise TypeError("Le nombre de port doit être un caractére strictement numerique !")

        if not isinstance(ouvriers , int):

                raise TypeError("Le nombre d'ouvriers doit être un nombre !")

        if nombre_ports <= 0 or nombre_ports > 65535 :

                raise ValueError("Le nombre de ports doit être compris entre 0 et 65535")
                
        ports = range(1,nombre_ports+1)

        with ThreadPoolExecutor(max_workers=ouvriers) as executeur :

                try :
 
                        for resultat in executeur.map(scan_1_port , ports) :

                                if resultat is not None :

                                        port , service = resultat

                                        print(f"|{style(f'{port:<6}')} | {style("OUVERT" , "gras_BLEU")} | {service:<12}")

                except KeyboardInterrupt :

                        return None

if __name__ == "__main__" :

        main(nombre_ports , ouvriers)