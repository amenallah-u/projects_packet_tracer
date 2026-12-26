# HOPE-UNIVERSITY : réseau de campus sécurisé

Projet Cisco Packet Tracer : VLANs, EtherChannel, pare-feu ASA, DMZ, Frame Relay, accès cellulaire, Wi-Fi et IoT.

![Topologie](images/topologie-complete.png)

## Architecture

```mermaid
graph LR
  M[Mobiles] --- CO[Central Office] --- MC[Mobile Core] --- I1[ISP1]
  I1 ---|Frame Relay| I2[ISP2] --- ASA
  ASA --- DMZ[SW-DMZ + serveurs]
  ASA --- MLS --- SW1 & SW2
  SW1 ---|EtherChannel| SW2
  SW1 & SW2 --- ACC[Switches d'accès VLAN 10-70]
```

## Contenu

| Dossier | Contenu |
|---|---|
| `packet-tracer/` | Fichier `.pkt` |
| `configs/` | Configurations par équipement |
| `docs/` | Rapport, adressage, services, tests |
| `images/` | Captures de la topologie |
| `scripts/` | Génération des commandes NTP |

## Utilisation

1. Ouvrir le fichier `.pkt` avec Cisco Packet Tracer.
2. Les fichiers de `configs/` sont des références à comparer avec les équipements.

## État

Site Web externe et NTP non validés. DHCP, DNS, mail, Wi-Fi et IoT à tester. Voir `docs/tests.md`.
