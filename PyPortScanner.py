import socket as skt #"Low level networking interface, should work on any UNIX based system"
import ipaddress as ip 

COMMON_TCP_PORTS = [20,21,22,23,25,53,67,68,69,80,110,111,123,135,137,138,139,143,161,162,443,445,500,514,520,631,993,995,1434,1723,1900,3306,3389,4500,5900,8080,49152]

#Attempt 1 (W3schools.com)
def GetAndPrintHostAndIP():
    hostname = skt.gethostname()

    ipaddr = skt.gethostbyname(hostname)

    print(f"Hostname : {hostname}")
    print (f"IP ADDRESS: {ipaddr}")
    return hostname, ipaddr

#Attempt 2 (idk)
#1. Create a socket (If im not wrong, it is like a software version of an ethernet port)
#2. Once it is created, TRY to connect to a port (80 for this attempt)
#3. Print the error (if any) or "SUCCESS!"

def CreateSocket(hostname, ipaddr):
    open_socket = skt.socket(family = skt.AF_INET, type = skt.SOCK_STREAM) #Family: Address family, # Type: TCP / UDP (TCP, in this case)

    try:
        open_socket = skt.create_connection((ipaddr, 80)) #This will try to create a connection to the host's ip address' port 80 (if open)
        print(f"SUCCESS! connection to {ipaddr}, port 80, established")
    except skt.timeout as tmt:
        print(f"Connection time-out... Error: {tmt}")
    except Exception as err:
        print(f"Unexpected error: {err}")

#Attempt 3 Popular ports
def readIPV4():
    while True:
        obj_ipaddr = input("Enter a valid IPV4 address:\n") 
        #verify ipv4
        try:
            ip.IPv4Address(obj_ipaddr)
        except ValueError as VE:
            print(f"Error: {VE}, Must be IPV4 address\n")
        else:
            print ("Ip válida...\n")
            break

    return obj_ipaddr

def PopTCPScan(obj_ipaddr):

    for port in COMMON_TCP_PORTS:

        try:
            connection = skt.create_connection((obj_ipaddr, port), timeout = 1) #This will try to create a connection to the host's ip address' port [port] (if open)
        
        except skt.timeout as tmt:
            print(f"Connection time-out for port {port} ({tmt})")
        except Exception as err:
            print(f"Unexpected error for port {port}: {err}")
        else:
            print(f"SUCCESS! connection to {obj_ipaddr}, port {port}, established")
            connection.close()
        


dir_ip = readIPV4()

PopTCPScan(dir_ip)
