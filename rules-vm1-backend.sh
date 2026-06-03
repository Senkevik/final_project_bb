#!/bin/bash
PROXY_IP="111.88.230.243"
iptables -F
iptables -X
iptables -P OUTPUT ACCEPT
iptables -P FORWARD DROP
iptables -A INPUT -i lo -j ACCEPT
iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
iptables -A INPUT -p tcp --dport 22 -j ACCEPT
iptables -A INPUT -p tcp -s "$PROXY_IP" --dport 8080 -j ACCEPT
iptables -P INPUT DROP
echo "Правила применены:"
iptables -L INPUT -n -v --line-numbers
