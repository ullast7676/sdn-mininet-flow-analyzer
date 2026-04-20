# SDN Mininet Flow Analyzer - Orange Problem

## Problem Statement
Implementation of an SDN-based solution using Mininet and POX controller demonstrating controller-switch interaction, flow rule design, and network behavior observation.

## Topology
- 4 switches (s1, s2, s3, s4) connected in a chain
- 8 hosts (h1-h8), 2 per switch
- Remote POX controller on port 6633

## Setup & Execution

### 1. Start POX Controller
```bash
cd ~/pox
python3 pox.py log.level --DEBUG forwarding.l2_learning
```

### 2. Start Mininet Topology
```bash
cd ~/sdn-project
sudo python3 topology.py
```

### 3. Test Commands
mininet> pingall
mininet> h1 ping -c 5 h8
mininet> h2 iperf -s &
mininet> h1 iperf -c 10.0.0.2 -t 5
mininet> dpctl dump-flows

## Expected Output
- pingall: 0% packet loss (56/56 received)
- ping latency: ~6ms across 4 switches
- iperf throughput: ~55 Gbits/sec
- Flow tables show match+action rules per switch

## Tools Used
- Mininet
- POX Controller (l2_learning)
- iperf
- dpctl