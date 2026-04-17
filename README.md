Flow Rule Timeout Manager
📌 Problem Statement

To implement timeout-based flow rule management in Software Defined Networking using an OpenFlow controller.

🎯 Objective:
Configure idle timeout and hard timeout
Automatically remove expired flow rules
Demonstrate flow lifecycle (install → expire → reinstall)

⚙️ Tools Used
Ubuntu 22.04
Mininet
POX Controller
OpenFlow Protocol
🧩 Topology

Single switch with 2 hosts (h1, h2) connected to switch s1.

🚀 Steps to Run

1. Start Controller

cd pox
./pox.py log.level --DEBUG timeout_controller

2. Start Mininet

sudo mn --topo single,2 --controller=remote,ip=127.0.0.1,port=6633

3. Test Connectivity

pingall

4. Check Flow Rules

sh ovs-ofctl dump-flows s1
🔬 Observations
Flow rules are installed when traffic is initiated
Flow rules expire after idle timeout
Controller logs show flow removal events
New flow rules are dynamically reinstalled when traffic resumes
📸 Screenshots

Included in repository:

Controller running (POX logs)
Mininet topology
pingall result
Flow table with timeout values
Timeout proof (flow expired + reinstalled)
✅ Conclusion

Timeout-based flow management ensures:

Efficient utilization of switch memory
Removal of stale flow entries
Dynamic and adaptive network behavior
