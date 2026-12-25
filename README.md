# PB03_PyPortScanner
# By Pablo Boada Rozo (PaBoad03)
This is my attempt at making an automated port scanner (kind of like NMAP)

I will use python. Don't know much else, I'll learn along the way.

I want to be able to run a full scan (all known ports) or a specific port scan. Eventually, I should be able to get what is running on each port.

## EDIT 1:
so, I used the "socket" module for this thigy.
learned how to create connections and handle specific exceptions for the connections.

I also used the ipaddress module, but only for checking whether an input is a valid IPV4 address.

### Functions.
1 TEST: GetAndPrintHostAndIP() - Just for learning...

2 TEST: CreateSocket() - Opens a socket (TCP (skt.SOCK_STREAM)) and attempts a connection to port 80 on a target IPV4 address

3 USED: readIPV4() - prompts the user for an IPV4 address and checks wether it is valid 

4 USED: PopTCPScan() - "Popular TCP Port Scan"... uses the same methodology as function 2, but inside a for loop (on a list of common tcp ports)

for now this will be it... I'll try the custom port scan soon.

## EDIT 2:

Custom port scan is here!

I installed the "netports" package (pip install netports) for checking validity of ports and sorting them (when entered by the user)

### New Functions:

5 USED: InsertCustomPorts() - prompts the user for ports separated by commas, then sorts them with netports (itcp())

6 USED: SpecificPortScan() - Basically the same as PopTCPScan(), but scans the ports chosen by the user.

### Menu:

Made a basic while True menu... :v

After entering the ip, you choose 1 for scanning popular ports, or 2 por your own ports.


## NEXT STEPS:

I'll probably improve upon the invalid input handling.

Also, I still want to know what is running on each port and fine tune the timeout times on the created connections.
