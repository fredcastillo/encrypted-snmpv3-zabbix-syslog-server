# PC1 — VPCS

Conectar PC1 al puerto `GigabitEthernet0/2` de SW1.

```text
ip 10.21.75.20/24 10.21.75.1
save
show ip
ping 10.21.75.1
ping 10.21.75.2
ping 10.21.75.10
```

La dirección `.20` está excluida del pool DHCP de R1.
