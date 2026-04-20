# SDN Mininet Flow Analyzer - Orange Problem

## Problem Statement
Implementation of an SDN-based solution using Mininet and POX controller that demonstrates:
- Controller-switch interaction using OpenFlow
- Flow rule design (match-action)
- Network behavior observation and analysis

## Topology Design
h1 --\        /-- h5
h2 -- s1 -- s2 -- s3 -- s4 -- h7
h3 --/   -- h4   -- h6     -- h8
- 4 OpenFlow switches (s1, s2, s3, s4) in a chain
- 8 hosts (h1-h8), 2 hosts per switch
- Remote POX controller listening on port 6633

## Setup & Execution

### Requirements
- Ubuntu (WSL2 or native)
- Mininet
- POX Controller (included via git clone)
- iperf

### Installation
```bash
# Install Mininet
sudo apt install mininet -y

# Install POX
git clone https://github.com/noxrepo/pox.git ~/pox
```

### 1. Start POX Controller (Terminal 1)
```bash
cd ~/pox
python3 pox.py log.level --DEBUG forwarding.l2_learning
```

### 2. Start Mininet Topology (Terminal 2)
```bash
cd ~/sdn-project
sudo python3 topology.py
```

## Test Scenarios

### Scenario 1 - Full Connectivity Test (pingall)

mininet> pingall
Expected: 0% packet loss (56/56 packets received)

### Scenario 2 - Latency Test (ping across 4 switches)

mininet> h1 ping -c 5 h8
Expected: ~6ms average latency

### Scenario 3 - Throughput Test (iperf)

mininet> h2 iperf -s &
mininet> h1 iperf -c 10.0.0.2 -t 5
Expected: ~55 Gbits/sec throughput

### Scenario 4 - Flow Table Inspection

mininet> dpctl dump-flows
Expected: Flow entries with match fields, actions, packet counts

## Expected Output
- pingall: 0% packet loss (56/56 received)
- ping latency: ~6ms across 4 switches
- iperf throughput: ~55 Gbits/sec
- Flow tables show priority, match fields, actions, timeouts

## Results & Proof of Execution

### pingall - Full Connectivity
![pingall](screenshots/pingall.png)

### Ping Latency
![ping](screenshots/ping.png)

### Flow Tables
![flows](screenshots/flows.png)

### iperf Throughput
![iperf](screenshots/iperf.png)

## SDN Concepts Demonstrated
- **packet_in events:** POX handles unknown packets and installs flow rules
- **Flow rules:** Match on MAC/IP src+dst, action = output port
- **Idle timeout:** 10 seconds, hard timeout 30 seconds
- **Learning switch:** Controller learns MAC-to-port mappings dynamically

## Tools Used
- Mininet — network emulation
- POX Controller — OpenFlow controller (l2_learning)
- iperf — throughput measurement
- dpctl — flow table inspection

## References
- Mininet Documentation: http://mininet.org
- POX Wiki: https://noxrepo.github.io/pox-doc/html/
- OpenFlow Spec: https://opennetworking.org/wp-content/uploads/2014/10/openflow-spec-v1.3.0.pdf
