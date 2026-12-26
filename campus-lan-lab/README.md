# Redundant Campus LAN (Cisco Packet Tracer)

Collapsed-core design with two multilayer switches, two access switches, inter-VLAN routing, gateway redundancy and voice VLAN.

![Topology](images/topology.png)

## Architecture

```mermaid
graph TD
  MLS1[MLS1 3560] ===|Po1 LACP Fa0/2-3| MLS2[MLS2 3560]
  MLS1 ---|Fa0/1 - Fa0/5| SW1[SW1 2960]
  MLS1 ---|Fa0/4 - Fa0/5| SW2[SW2 2960]
  MLS2 ---|Fa0/4 - Fa0/6| SW1
  MLS2 ---|Fa0/1 - Fa0/6| SW2
  SW1 --- A[IT / Management PCs]
  SW1 --- B[IP Phones + Sales PCs]
  SW2 --- C[IT / Management PCs]
```

## VLANs and addressing

| VLAN | Name | Subnet | Virtual gateway | MLS1 | MLS2 | HSRP active / STP root |
|---|---|---|---|---|---|---|
| 10 | IT | 10.0.0.0/24 | .1 | .2 | .3 | MLS1 |
| 20 | MANAGEMENT | 20.0.0.0/24 | .1 | .2 | .3 | MLS2 |
| 30 | SALES | 30.0.0.0/24 | .1 | .2 | .3 | MLS1 |
| 99 | NETMGMT | 192.168.99.0/24 | .1 | .2 | .3 | MLS1 |
| 200 | VOICE_SALES | 40.0.0.0/24 | .1 | .2 | .3 | MLS2 |
| 999 | NATIVE (unused) | none | - | - | - | - |

Access switch management: SW1 `192.168.99.11`, SW2 `192.168.99.12`.

## Access ports

| Switch | Ports | Use |
|---|---|---|
| SW1, SW2 | Fa0/1-2 | VLAN 10 |
| SW1, SW2 | Fa0/3-4 | VLAN 20 |
| SW1 | Fa0/7-8 | Data VLAN 30, voice VLAN 200 |
| SW1, SW2 | Fa0/5-6 | 802.1Q uplinks |

## Features

- LACP EtherChannel between the core switches
- Rapid PVST+ with root load balancing
- HSRPv2 aligned with the STP root
- DHCP split between MLS1 and MLS2
- Port security, PortFast, BPDU guard, DHCP snooping
- SSHv2, unused ports shut down

## Deployment

1. Paste `configs/MLS1.txt`, then `MLS2.txt`, `SW1.txt`, `SW2.txt` into each CLI.
2. Replace every `<PASSWORD>` before pasting.
3. Set the PCs to DHCP.

## Verification

```
show cdp neighbors
show etherchannel summary
show interfaces trunk
show spanning-tree vlan 10
show standby brief
show vlan brief
show ip dhcp binding
```

Failover test: run a continuous ping between VLANs, then shut down the uplink of the active path.

## Limitations

IP phones get VLAN and IP settings, but calls need a CME router (for example a 2811), which is not part of this lab.
