# Config NTP pour tous les equipments

NTP_DMZ = "192.168.80.13"  # NTP server fl DMZ
ISP2_IP = "8.8.8.1"        # source NTP l les routeurs barra

# [nom, VLAN management, IP]
SWITCHES = [
    ["SW-ADMIN", "10", "192.168.10.2"],
    ["SW-ENSEIGNEMENT", "20", "192.168.20.2"],
    ["SW-RECHERCHE", "30", "192.168.30.2"],
    ["SW-IOT", "40", "192.168.40.2"],
    ["SW-INVITE", "50", "192.168.50.2"],
    ["SW-SECURITE", "60", "192.168.60.2"],
    ["SW-TECHNIQUE", "70", "192.168.70.2"],
    ["SW-CORE1", "70", "192.168.70.3"],
    ["SW-CORE2", "70", "192.168.70.4"],
    ["SW-DMZ", "80", "192.168.80.2"]
]


def afficher(nom, lignes):
    print("========== " + nom + " ==========")
    print("enable")
    print("configure terminal")
    for ligne in lignes:
        print(ligne)
    print("end")
    print("write memory")
    print("")


for sw in SWITCHES:
    afficher(sw[0], [
        "interface vlan " + sw[1],
        " ip address " + sw[2] + " 255.255.255.0",
        " no shutdown",
        " exit",
        "ip default-gateway 192.168." + sw[1] + ".1",
        "ntp server " + NTP_DMZ
    ])

afficher("MLS", ["ntp server " + NTP_DMZ])
afficher("ASA", ["ntp server " + NTP_DMZ])
afficher("ISP2", ["ntp master 3"])
afficher("ISP1", ["ntp server " + ISP2_IP])
afficher("MobileCore", ["ntp server " + ISP2_IP])
