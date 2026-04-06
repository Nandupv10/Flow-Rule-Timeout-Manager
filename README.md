# Flow Rule Timeout Manager
## 📌 Problem Statement

To implement timeout-based flow rule management in Software Defined Networking.

## 🎯 Objective

* Configure idle timeout and hard timeout
* Remove expired flow rules
* Demonstrate lifecycle of flow entries

## ⚙️ Tools Used

* Ubuntu 22.04
* Mininet
* Ryu Controller

## 🧩 Topology

Single switch with 3 hosts.

## 🚀 Steps to Run

1. Start controller:
   ryu-manager timeout_controller.py

2. Start Mininet:
   sudo mn --topo single,3 --controller remote

3. Test connectivity:
   pingall

4. Check flow rules:
   sh ovs-ofctl dump-flows s1

## 🔬 Observations

* Flow rules are created when traffic starts
* Flow rules are removed after timeout
* New rules are created again when traffic resumes

## 📸 Screenshots

Included in repository:

* Controller running
* pingall result
* Flow table before timeout
* Flow table after timeout

## ✅ Conclusion

Timeout-based flow management ensures efficient use of switch memory and dynamic network behavior.
