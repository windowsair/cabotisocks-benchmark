# Cabotisocks Benchmark

TCP throughput benchmark of different transparent proxy solutions using iperf3.

## Test Environment

| Component    | Specification                          |
|-------------|----------------------------------------|
| CPU         | Intel Ultra 7 270K Plus                |
| Server      | KVM guest, pinned to one performance core |
| Client      | KVM guest, pinned to one performance core |
| Interconnect | virtio-net                             |
| Memory      | 16 GB                                  |
| Kernel      | 6.8                                    |

Client:

```
enp2s0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 9000
        inet 10.0.0.20  netmask 255.255.255.0  broadcast 0.0.0.0
        inet6 fe80::5054:ff:fe16:415a  prefixlen 64  scopeid 0x20<link>
        ether 52:54:00:16:41:5a  txqueuelen 1000  (Ethernet)
        RX packets 11272602  bytes 409312364776 (409.3 GB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 13229677  bytes 584596778465 (584.5 GB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
```

Server:

```
enp2s0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 9000
        inet 10.0.0.10  netmask 255.255.255.0  broadcast 0.0.0.0
        inet6 fe80::5054:ff:feb2:5862  prefixlen 64  scopeid 0x20<link>
        ether 52:54:00:b2:58:62  txqueuelen 1000  (Ethernet)
        RX packets 30447085  bytes 1357003892339 (1.3 TB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 21845124  bytes 713408577528 (713.4 GB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
```

## Solutions Under Test

- raw (direct connection)
- cabotisocks v0.1.0
- dae v2.0.0
- graftcp v0.8.3
- hev-tproxy v2.11.0
- tun2socks v2.7.0

## Results

See [result.md](result.md)

![updaload](upload.png)
![download](download.png)
