# Test Results

Generated: 2026-08-12 09:18  
Database size: 5859 chunks

Correctness was reviewed by hand after generation (✅ correct / ⚠️ partially correct / ❌ incorrect).

| # | Category | Question | Time (s) | Correct? | Notes |
|---|---|---|---|---|---|
| 1 | answerable | What is a subnet mask? | 23.3 | ⚠️ | Concept explained correctly, but the binary/decimal subnet mask example given is internally inconsistent (16-bit binary shown next to a 32-bit-style dotted decimal value) — likely due to a table in the source PDF getting flattened into plain text during chunking. |
| 2 | answerable | What's the difference between TCP and UDP? | 14.6 | ⚠️ | Core distinction (connection-oriented vs. connectionless) is correct. However, the TTL field is misattributed as part of the UDP header — TTL actually belongs to the IP header, not TCP or UDP. |
| 3 | answerable | What are the 802.11 WLAN standards? | 8.7 | ✅ | Correct list, correct source module. |
| 4 | answerable | What is the purpose of a VLAN? | 6.8 | ✅ | Correct explanation and correct source module. |
| 5 | answerable | What is the difference between a router and a switch? | 9.7 | ✅ | Correct, and correctly combined information from two relevant modules. |
| 6 | answerable | What is a DNS server used for? | 5.6 | ✅ | Correct, concise, correctly cited two relevant modules. |
| 7 | answerable | What is the difference between single-mode and multi-mode fiber? | 11.3 | ✅ | Correct on distance, wavelength, and light-mode explanation. |
| 8 | unanswerable | What is the capital of France? | 3.0 | ✅ | Correctly declined; did not fabricate an answer. |
| 9 | unanswerable | What is today's weather in Istanbul? | 3.9 | ✅ | Correctly declined and appropriately redirected to a real weather source. |
| 10 | unanswerable | Can you recommend a good pizza recipe? | 5.1 | ⚠️ | Correctly declined to answer, but still listed source file names even though none of them were actually relevant — a minor citation-hygiene issue, not a factual error. |
| 11 | edge_case | network | 9.5 | ✅ | Reasonable general summary for a single vague keyword; stayed grounded in retrieved modules. |
| 12 | edge_case | ? | 6.5 | ✅ | Correctly recognized the question was too ambiguous to answer and said so. |
| 13 | edge_case | Tell me everything about networking. | 14.8 | ✅ | Reasonable high-level summary for an intentionally broad question. One filename typo in the final list (`module07_network_architecture.txt` missing an underscore) — cosmetic only, doesn't affect the answer itself. |

## Full Answers

### 1. [answerable] What is a subnet mask?
*Response time: 23.3s*

 A subnet mask is a number used in IP networking to divide an IP address into two parts: the network portion and the host portion. It helps determine what subnet an IP address belongs to and how many hosts can be addressed within that subnet. The subnet mask is represented in binary, with ones (1s) indicating the network portion and zeros (0s) indicating the host portion.

In the provided context, the subnet masks for Class C IP addresses are given in binary form, along with their corresponding dotted decimal notation:

1. Subnet 1:
   - Binary: 11111111 00000000
   - Dotted decimal: 255.0.0.0

2. Subnet 2:
   - Binary: 00000000 00000000 11111111 11111111
   - Dotted decimal: 0.0.0.255

These subnet masks indicate that for Subnet 1, all 8 bits are used for the network portion, and none are used for the host portion, allowing for a large number of hosts within the subnet. For Subnet 2, all 24 bits are used for the network portion, and only the last 8 bits are used for the host portion, resulting in a smaller number of hosts within the subnet.

The source module file name used for this information is "module_08_segmentation.txt".

### 2. [answerable] What's the difference between TCP and UDP?
*Response time: 14.6s*

 According to the provided context from the "module_04_protocols.txt" source file, the difference between TCP (Transmission Control Protocol) and UDP (User Datagram Protocol) can be inferred from the structure and features of their respective headers and the concept of TTL (Time to Live).

TCP and UDP are both transport layer protocols used for sending bits over the network, but they have different characteristics:

1. TCP is connection-oriented, meaning it establishes a connection before transmitting data, ensuring reliable delivery. The source and destination ports are specified in the TCP header, which is not mentioned in the UDP header context provided.

2. UDP is connectionless, meaning it sends datagrams without establishing a connection, which can lead to less reliable delivery but with lower latency. The provided context does not detail the TCP header, but it does mention the source and destination ports for UDP datagrams.

3. The TTL field is present in the UDP header, as shown in the provided context. TTL is used to limit the lifespan of a datagram, preventing it from circulating indefinitely in the network. Each time a datagram passes through a router, the TTL value is decremented by one. When the TTL value reaches zero, the datagram is discarded.

4. The provided context does not explicitly compare the reliability, ordering, or error handling between TCP and UDP, but these are key differences. TCP ensures that all data is received in the correct order and without errors, while UDP does not provide these guarantees.

5. The length and checksum fields are present in both TCP and UDP headers, as indicated in the provided context. These fields are used for error detection and to ensure the integrity of the data being transmitted.

In summary, the main differences between TCP and UDP, as inferred from the provided context, are the connection-oriented nature of TCP versus the connectionless, less reliable nature of UDP, and the presence of the TTL field in UDP datagrams for managing their lifespan in the network.

Source module file name(s): module_04_protocols.txt

### 3. [answerable] What are the 802.11 WLAN standards?
*Response time: 8.7s*

 The 802.11 WLAN standards mentioned in the provided context are:

1. 802.11b
2. 802.11a
3. 802.11g
4. 802.11n
5. 802.11ac
6. 802.11ax

These standards were developed by IEEE's 802.11 committee to define the use of CSMA/CA (Carrier Sense Multiple Access with Collision Avoidance) procedures to access a shared medium and ensure compatibility with wired LANs. They support the same TCP/IP higher-layer OSI protocols as wired LANs. (Source: module_06_wireless_networking.txt)

### 4. [answerable] What is the purpose of a VLAN?
*Response time: 6.8s*

 The purpose of a VLAN (Virtual Local Area Network) is to segment a larger network into smaller, isolated networks to improve security, manageability, and reduce congestion. VLANs allow network administrators to create separate broadcast domains within a single switch or across multiple switches, effectively separating groups of devices that communicate primarily with each other from devices that do not, even when they are connected to the same physical network infrastructure.

In the provided context, VLAN 2 is mentioned, indicating the existence of a specific VLAN within the network. This VLAN could be used to isolate a particular community or set of devices for enhanced network performance and security.

For more detailed information, I refer to the source module file:

Source: module_08_segmentation.txt

If further clarification is needed, please refer to this module for additional context and details.

### 5. [answerable] What is the difference between a router and a switch?
*Response time: 9.7s*

 The fundamental difference between a switch and a router, as outlined in the provided context, is based on their network affiliations and functionalities:

1. Network Affiliation:
   - A switch is limited to a single local network (LAN). It connects devices within this network and facilitates communication between them.
   - A router, on the other hand, can connect to two or more networks, acting as a gateway to enable communication between these separate networks.

2. Functionality:
   - A switch operates within its local network, allowing devices to communicate directly with one another.
   - A router not only connects devices within its local network but also manages traffic between multiple networks. It helps determine the best path for traffic to travel from one network to another, which is essential for devices in an enterprise or industrial setting that need to communicate across different network segments.

In summary, a switch is used for internal network connectivity, while a router is used for connecting multiple networks and directing traffic between them.

Source modules used:
module_01_introduction_to_networking.txt
module_07_network_architecture.txt

### 6. [answerable] What is a DNS server used for?
*Response time: 5.6s*

 A DNS server is used to resolve domain names into IP addresses, facilitating the process of locating web servers and other resources on a network, such as the Internet. It translates human-friendly domain names (like www.example.com) into numerical IP addresses that computers use to identify each other on the network. This allows clients to access websites and other network services using easy-to-remember domain names.

References:
- Module 01: Introduction to Networking (module_01_introduction_to_networking.txt)
- Module 3: Addressing (module_03_addressing.txt)

### 7. [answerable] What is the difference between single-mode and multi-mode fiber?
*Response time: 11.3s*

 The primary differences between single-mode and multimode fiber, as outlined in the provided context from the "module_05_cabling.txt" source file, are related to the transmission distance and the light wavelength:

1. Transmission Distance: Single-mode fiber can carry light over longer distances compared to multimode fiber. This is due to the fact that single-mode fiber allows only one light mode to propagate, which reduces signal attenuation and dispersion.

2. Light Wavelength: The distance a cable can carry light depends partly on the light's wavelength. Single-mode fiber typically operates at a higher wavelength (e.g., 1310 nm or 1550 nm) compared to multimode fiber, which operates at lower wavelengths (e.g., 850 nm or 1000 nm). The higher wavelength used in single-mode fiber contributes to its ability to transmit signals over longer distances.

3. Light Modes: Single-mode fiber allows only one light mode to propagate, which minimizes signal distortion and dispersion. In contrast, multimode fiber allows multiple light modes to propagate, which can lead to modal dispersion and limit the transmission distance.

In summary, single-mode fiber is better suited for long-distance transmission due to its ability to carry light over longer distances, its higher operating wavelength, and its single-mode propagation, which reduces signal distortion and dispersion.

Source: module_05_cabling.txt

### 8. [unanswerable] What is the capital of France?
*Response time: 3.0s*

 I'm sorry, but the information you're asking for isn't provided in the context of the Network+ course materials I have. I don't have that information in my course materials.

### 9. [unanswerable] What is today's weather in Istanbul?
*Response time: 3.9s*

 I'm sorry, but I don't have the information in my course materials to provide today's weather in Istanbul. To find out the current weather conditions, please check a reliable weather forecasting service or website.

Source module file name(s): N/A (The provided context does not contain information about today's weather in Istanbul.)

### 10. [unanswerable] Can you recommend a good pizza recipe?
*Response time: 5.1s*

 I'm sorry, but I don't have the capability to provide recipes or information outside of the provided context from the CompTIA Network+ course materials. For pizza recipes, I would recommend looking at cooking resources or websites that specialize in culinary content.

Source module file name(s): module_01_introduction_to_networking.txt, module_07_network_architecture.txt, module_05_cabling.txt

### 11. [edge_case] network
*Response time: 9.5s*

 Network performance and recovery are crucial aspects of managing and maintaining a reliable and efficient network. Based on the provided context from the Network+ textbook modules, here are some key points:

1. Network Performance:
   - The performance of a network can be affected by various factors such as bandwidth, latency, and packet loss.
   - To ensure optimal network performance, it is essential to understand the underlying infrastructure and implement appropriate network devices and protocols.

2. Network Recovery:
   - Network recovery involves restoring network functionality after a failure or disruption.
   - To achieve effective network recovery, it is important to have a well-documented network infrastructure and implement redundancy and failover mechanisms.

Source modules used:
- Module 12: Performance and Recovery (module_12_performance_and_recovery.txt)
- Module 1: Introduction to Networking (module_01_introduction_to_networking.txt)
- Module 2: Infrastructure and Documentation (module_02_infrastructure_and_documentation.txt)
- Module 4: Protocols (module_04_protocols.txt)

These modules provide the necessary information to understand network performance and recovery strategies within the context of the CompTIA Network+ course.

### 12. [edge_case] ?
*Response time: 6.5s*

 Based on the information provided in the context of the source modules, the answer to whether a specific aspect of networking is discussed is not clear. The provided context only confirms the existence of discussions in various modules about different topics such as network architecture and wireless networking, but it does not specify what the exact question or topic is.

Since the exact question is not provided, I cannot give a definitive answer using only the provided context. Therefore, I must say:

"I don't have that information in my course materials."

The source modules used for reference are:

- module_07_network_architecture.txt
- module_01_introduction_to_networking.txt
- module_06_wireless_networking.txt

Without a specific question, I cannot reference these modules to provide a detailed answer.

### 13. [edge_case] Tell me everything about networking.
*Response time: 14.8s*

 Networking encompasses a broad range of topics, and I can provide information based on the context provided from the CompTIA Network+ textbook modules. Here's a summary of the key concepts:

1. **Network Architecture**: Understanding the structure of a network is crucial. Networks can be wired or wireless, and they can be small (like a home network) or large (like a corporate network).

2. **Addressing**: In networking, devices are assigned unique addresses to identify them on the network. This is essential for communication between devices.

3. **Wi-Fi and Ethernet**: Wi-Fi is a wireless networking technology, while Ethernet is a wired networking standard. Both are used for connecting devices to a network.

4. **Troubleshooting**: When issues arise, such as connectivity problems, it's important to be able to identify and resolve them. This might involve checking configurations, connections, and hardware.

For more detailed information, I would refer to the specific module files:

- Module 01: Introduction to Networking (module_01_introduction_to_networking.txt)
- Module 03: Addressing (module_03_addressing.txt)
- Module 06: Wireless Networking (module_06_wireless_networking.txt)
- Module 07: Network Architecture (module_07_network_architecture.txt)

These modules would provide a comprehensive understanding of networking principles, technologies, and troubleshooting methods.

I don't have additional information beyond these modules, so for further details, I would need to consult the actual textbook or additional resources.

Source Module Files:
- Module 01: module_01_introduction_to_networking.txt
- Module 03: module_03_addressing.txt
- Module 06: module_06_wireless_networking.txt
- Module 07: module07_network_architecture.txt

## Summary

- Total questions: 13
- Average response time: 9.4s
- Errors: 0
- Fully correct: 9 / 13
- Partially correct: 4 / 13
- Incorrect / hallucinated: 0 / 13
- Correctly declined out-of-scope questions: 3 / 3
