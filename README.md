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
