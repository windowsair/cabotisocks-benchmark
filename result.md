# Overview

- cabotisocks v0.1.0
- dae v2.0.0
- graftcp v0.8.3
- hev-tproxy v2.11.0
- tun2socks v2.7.0

## RAW

Upload

ubuntu@kvm-test-client:~/usr/bin$ iperf3 -c 10.0.0.10
Connecting to host 10.0.0.10, port 5201
[  5] local 10.0.0.20 port 33984 connected to 10.0.0.10 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  8.25 MBytes  69.1 Mbits/sec   10   8.74 KBytes
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec    1   8.74 KBytes
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec    0   8.74 KBytes
[  5]   3.00-4.00   sec  5.17 GBytes  44.4 Gbits/sec  3423   1.41 MBytes
[  5]   4.00-5.00   sec  5.78 GBytes  49.6 Gbits/sec  2398   1.60 MBytes
[  5]   5.00-6.00   sec  6.03 GBytes  51.8 Gbits/sec  3683   2.27 MBytes
[  5]   6.00-7.00   sec  5.90 GBytes  50.7 Gbits/sec  1603   2.07 MBytes
[  5]   7.00-8.00   sec  5.98 GBytes  51.4 Gbits/sec  4233   1.96 MBytes
[  5]   8.00-9.00   sec  6.09 GBytes  52.3 Gbits/sec  2771   1.80 MBytes
[  5]   9.00-10.00  sec  6.32 GBytes  54.3 Gbits/sec  5915   1.70 MBytes
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.00  sec  41.3 GBytes  35.5 Gbits/sec  24037             sender
[  5]   0.00-10.00  sec  41.3 GBytes  35.5 Gbits/sec                  receiver

---

Download

ubuntu@kvm-test-client:~/usr/bin$ iperf3 -c 10.0.0.10 -R
Connecting to host 10.0.0.10, port 5201
Reverse mode, remote host 10.0.0.10 is sending
[  5] local 10.0.0.20 port 36486 connected to 10.0.0.10 port 5201
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-1.00   sec  1.00 MBytes  8.38 Mbits/sec
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   3.00-4.00   sec  4.25 GBytes  36.6 Gbits/sec
[  5]   4.00-5.00   sec  5.14 GBytes  44.1 Gbits/sec
[  5]   5.00-6.00   sec  5.16 GBytes  44.3 Gbits/sec
[  5]   6.00-7.00   sec  5.10 GBytes  43.8 Gbits/sec
[  5]   7.00-8.00   sec  5.06 GBytes  43.5 Gbits/sec
[  5]   8.00-9.00   sec  5.06 GBytes  43.5 Gbits/sec
[  5]   9.00-10.00  sec  5.10 GBytes  43.8 Gbits/sec
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.00  sec  35.0 GBytes  30.1 Gbits/sec  7318             sender
[  5]   0.00-10.00  sec  34.9 GBytes  30.0 Gbits/sec                  receiver

iperf Done.

## cabotisocks

Upload

ubuntu@kvm-test-client:~$ iperf3 -c 10.0.0.10
Connecting to host 10.0.0.10, port 5201
[  5] local 127.0.0.1 port 40258 connected to 127.0.0.1 port 1081
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  4.73 GBytes  40.6 Gbits/sec    0    639 KBytes
[  5]   1.00-2.00   sec  1.98 GBytes  17.0 Gbits/sec    0    639 KBytes
[  5]   2.00-3.00   sec  1.35 GBytes  11.6 Gbits/sec    0    639 KBytes
[  5]   3.00-4.00   sec  1.42 GBytes  12.2 Gbits/sec    0    639 KBytes
[  5]   4.00-5.00   sec  3.82 GBytes  32.9 Gbits/sec    0    639 KBytes
[  5]   5.00-6.00   sec  3.69 GBytes  31.7 Gbits/sec    0    639 KBytes
[  5]   6.00-7.00   sec  3.67 GBytes  31.5 Gbits/sec    0    639 KBytes
[  5]   7.00-8.00   sec  3.73 GBytes  32.0 Gbits/sec    0    639 KBytes
[  5]   8.00-9.00   sec  3.68 GBytes  31.6 Gbits/sec    0    639 KBytes
[  5]   9.00-10.00  sec  3.78 GBytes  32.4 Gbits/sec    0    639 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.00  sec  32.5 GBytes  27.9 Gbits/sec    0             sender
[  5]   0.00-10.04  sec  23.1 GBytes  19.8 Gbits/sec                  receiver

--

Download

ubuntu@kvm-test-client:~$ iperf3 -c 10.0.0.10 -R
Connecting to host 10.0.0.10, port 5201
Reverse mode, remote host 10.0.0.10 is sending
[  5] local 127.0.0.1 port 39070 connected to 127.0.0.1 port 1081
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-1.00   sec   384 KBytes  3.14 Mbits/sec
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   3.00-4.00   sec  1.46 GBytes  12.5 Gbits/sec
[  5]   4.00-5.00   sec  1.23 GBytes  10.5 Gbits/sec
[  5]   5.00-6.00   sec  1.29 GBytes  11.0 Gbits/sec
[  5]   6.00-7.00   sec  1.46 GBytes  12.5 Gbits/sec
[  5]   7.00-8.00   sec  1.26 GBytes  10.8 Gbits/sec
[  5]   8.00-9.00   sec  1.43 GBytes  12.3 Gbits/sec
[  5]   9.00-10.00  sec  1.28 GBytes  11.0 Gbits/sec
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.04  sec  9.59 GBytes  8.20 Gbits/sec  1827             sender
[  5]   0.00-10.00  sec  9.40 GBytes  8.07 Gbits/sec                  receiver

## dae

Upload

ubuntu@kvm-test-client:~$ iperf3 -c 10.0.0.10
Connecting to host 10.0.0.10, port 5201
[  5] local 10.0.0.20 port 41176 connected to 10.0.0.10 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  17.6 MBytes   148 Mbits/sec    2   2.40 MBytes
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec    0   2.40 MBytes
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec    0   2.40 MBytes
[  5]   3.00-4.00   sec  2.97 GBytes  25.5 Gbits/sec   20   54.6 MBytes
[  5]   4.00-5.00   sec  3.04 GBytes  26.1 Gbits/sec   29   66.4 MBytes
[  5]   5.00-6.00   sec  2.99 GBytes  25.6 Gbits/sec   36   66.4 MBytes
[  5]   6.00-7.00   sec  3.04 GBytes  26.1 Gbits/sec   22   73.2 MBytes
[  5]   7.00-8.00   sec  2.93 GBytes  25.2 Gbits/sec   42   73.2 MBytes
[  5]   8.00-9.00   sec  2.93 GBytes  25.2 Gbits/sec   36   73.2 MBytes
[  5]   9.00-10.00  sec  3.03 GBytes  26.0 Gbits/sec   30   73.2 MBytes
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.00  sec  20.9 GBytes  18.0 Gbits/sec  217             sender
[  5]   0.00-10.42  sec  20.9 GBytes  17.3 Gbits/sec                  receiver

iperf Done.

---

Download

ubuntu@kvm-test-client:~$ iperf3 -c 10.0.0.10 -R
Connecting to host 10.0.0.10, port 5201
Reverse mode, remote host 10.0.0.10 is sending
[  5] local 10.0.0.20 port 46614 connected to 10.0.0.10 port 5201
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-1.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   2.00-3.00   sec   229 MBytes  1.92 Gbits/sec
[  5]   3.00-4.00   sec  2.41 GBytes  20.7 Gbits/sec
[  5]   4.00-5.00   sec  2.53 GBytes  21.7 Gbits/sec
[  5]   5.00-6.00   sec  2.53 GBytes  21.8 Gbits/sec
[  5]   6.00-7.00   sec  2.44 GBytes  20.9 Gbits/sec
[  5]   7.00-8.00   sec  2.55 GBytes  21.9 Gbits/sec
[  5]   8.00-9.00   sec  2.63 GBytes  22.5 Gbits/sec
[  5]   9.00-10.00  sec  2.55 GBytes  22.0 Gbits/sec
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.42  sec  18.1 GBytes  14.9 Gbits/sec  115             sender
[  5]   0.00-10.00  sec  17.9 GBytes  15.4 Gbits/sec                  receiver

## graftcp

Upload

ubuntu@kvm-test-client:~/usr/bin$ ./graftcp   --socks5 10.0.0.10:1080 iperf3 -c 10.0.0.10
Connecting to host 10.0.0.10, port 5201
[  5] local 127.0.0.1 port 35836 connected to 127.0.0.2 port 39679
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  72.4 MBytes   606 Mbits/sec    0   3.25 MBytes
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec    0   3.25 MBytes
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec    0   3.25 MBytes
[  5]   3.00-4.00   sec  2.91 GBytes  25.0 Gbits/sec    6   38.9 MBytes
[  5]   4.00-5.00   sec  3.15 GBytes  27.0 Gbits/sec   28   60.4 MBytes
[  5]   5.00-6.00   sec  3.22 GBytes  27.6 Gbits/sec   30   63.4 MBytes
[  5]   6.00-7.00   sec  3.20 GBytes  27.4 Gbits/sec   34   63.4 MBytes
[  5]   7.00-8.00   sec  3.20 GBytes  27.6 Gbits/sec   29   66.6 MBytes
[  5]   8.00-9.00   sec  3.29 GBytes  28.2 Gbits/sec   31   66.6 MBytes
[  5]   9.00-10.00  sec  3.24 GBytes  27.8 Gbits/sec   34   66.6 MBytes
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.00  sec  22.3 GBytes  19.1 Gbits/sec  192             sender
[  5]   0.00-10.04  sec  22.0 GBytes  18.8 Gbits/sec                  receiver

---

Download

ubuntu@kvm-test-client:~/usr/bin$ ./graftcp   --socks5 10.0.0.10:1080 iperf3 -c 10.0.0.10 -R
Connecting to host 10.0.0.10, port 5201
Reverse mode, remote host 10.0.0.10 is sending
[  5] local 127.0.0.1 port 46216 connected to 127.0.0.2 port 37287
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-1.00   sec  1.75 MBytes  14.7 Mbits/sec
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   3.00-4.00   sec  2.07 GBytes  17.8 Gbits/sec
[  5]   4.00-5.00   sec  1.85 GBytes  15.9 Gbits/sec
[  5]   5.00-6.00   sec  2.31 GBytes  19.8 Gbits/sec
[  5]   6.00-7.00   sec  2.52 GBytes  21.6 Gbits/sec
[  5]   7.00-8.00   sec  2.52 GBytes  21.6 Gbits/sec
[  5]   8.00-9.00   sec  2.71 GBytes  23.3 Gbits/sec
[  5]   9.00-10.00  sec  2.92 GBytes  25.2 Gbits/sec
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.04  sec  17.0 GBytes  14.5 Gbits/sec   50             sender
[  5]   0.00-10.00  sec  16.9 GBytes  14.5 Gbits/sec                  receiver

iperf Done.

## tun2socks

```bash
sudo ./tun2socks-linux-amd64-v3 --device tun0 --proxy socks5://10.0.0.10:1080 --interface enp2s0  --fwmark 100
```

---

Upload

root@kvm-test-client:/home/ubuntu# iperf3 -c 10.0.0.10
Connecting to host 10.0.0.10, port 5201
[  5] local 10.0.0.20 port 45638 connected to 10.0.0.10 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  2.25 MBytes  18.9 Mbits/sec    0    277 KBytes
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec    0    277 KBytes
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec    0    277 KBytes
[  5]   3.00-4.00   sec   220 MBytes  1.84 Gbits/sec    0    515 KBytes
[  5]   4.00-5.00   sec   246 MBytes  2.07 Gbits/sec    0    515 KBytes
[  5]   5.00-6.00   sec   257 MBytes  2.16 Gbits/sec    1    458 KBytes
[  5]   6.00-7.00   sec   249 MBytes  2.09 Gbits/sec    0    515 KBytes
[  5]   7.00-8.00   sec   250 MBytes  2.10 Gbits/sec    0    515 KBytes
[  5]   8.00-9.00   sec   250 MBytes  2.10 Gbits/sec    0    515 KBytes
[  5]   9.00-10.00  sec   246 MBytes  2.06 Gbits/sec    0    515 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.00  sec  1.68 GBytes  1.44 Gbits/sec    1             sender
[  5]   0.00-10.04  sec  1.68 GBytes  1.44 Gbits/sec                  receiver

iperf Done.

---

Download

root@kvm-test-client:/home/ubuntu# iperf3 -c 10.0.0.10 -R
Connecting to host 10.0.0.10, port 5201
Reverse mode, remote host 10.0.0.10 is sending
[  5] local 10.0.0.20 port 44642 connected to 10.0.0.10 port 5201
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-1.00   sec  1.00 MBytes  8.38 Mbits/sec
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   3.00-4.00   sec   170 MBytes  1.42 Gbits/sec
[  5]   4.00-5.00   sec   187 MBytes  1.57 Gbits/sec
[  5]   5.00-6.00   sec   197 MBytes  1.65 Gbits/sec
[  5]   6.00-7.00   sec   180 MBytes  1.52 Gbits/sec
[  5]   7.00-8.00   sec   185 MBytes  1.55 Gbits/sec
[  5]   8.00-9.00   sec   173 MBytes  1.45 Gbits/sec
[  5]   9.00-10.00  sec   185 MBytes  1.55 Gbits/sec
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.04  sec  1.31 GBytes  1.12 Gbits/sec   55             sender
[  5]   0.00-10.00  sec  1.25 GBytes  1.07 Gbits/sec                  receiver

iperf Done.

## hev-tproxy

```bash
iptables -t mangle -A OUTPUT -m mark --mark 0x64 -j RETURN
iptables -t mangle -A OUTPUT -d 10.0.0.10 -p tcp -j MARK --set-mark 0x440

iptables -t mangle -A PREROUTING -m mark --mark 0x440 -p tcp -j TPROXY --on-port 1088
--tproxy-mark 0x440

ip rule add fwmark 0x440 table 100
ip route add local default dev lo table 100
```

---

Upload

ubuntu@kvm-test-client:~$ iperf3 -c 10.0.0.10
Connecting to host 10.0.0.10, port 5201
[  5] local 10.0.0.20 port 56492 connected to 10.0.0.10 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  33.9 MBytes   284 Mbits/sec    0   1.11 MBytes
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec    0   1.11 MBytes
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec    0   1.11 MBytes
[  5]   3.00-4.00   sec  2.48 GBytes  21.3 Gbits/sec    1   33.9 MBytes
[  5]   4.00-5.00   sec  3.11 GBytes  26.7 Gbits/sec    4   53.6 MBytes
[  5]   5.00-6.00   sec  3.18 GBytes  27.3 Gbits/sec    8   56.3 MBytes
[  5]   6.00-7.00   sec  3.18 GBytes  27.2 Gbits/sec    5   62.1 MBytes
[  5]   7.00-8.00   sec  3.08 GBytes  26.5 Gbits/sec    2   65.2 MBytes
[  5]   8.00-9.00   sec  3.04 GBytes  26.1 Gbits/sec    4   65.2 MBytes
[  5]   9.00-10.01  sec  3.09 GBytes  26.3 Gbits/sec    8   65.2 MBytes
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.01  sec  21.2 GBytes  18.2 Gbits/sec   32             sender
[  5]   0.00-10.05  sec  20.9 GBytes  17.9 Gbits/sec                  receiver

---

Download

ubuntu@kvm-test-client:~$ iperf3 -c 10.0.0.10 -R
Connecting to host 10.0.0.10, port 5201
Reverse mode, remote host 10.0.0.10 is sending
[  5] local 10.0.0.20 port 42352 connected to 10.0.0.10 port 5201
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-1.00   sec   256 KBytes  2.09 Mbits/sec
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec
[  5]   3.00-4.00   sec  2.37 GBytes  20.3 Gbits/sec
[  5]   4.00-5.00   sec  2.36 GBytes  20.4 Gbits/sec
[  5]   5.00-6.00   sec  2.41 GBytes  20.7 Gbits/sec
[  5]   6.00-7.00   sec  2.44 GBytes  20.9 Gbits/sec
[  5]   7.00-8.00   sec  2.41 GBytes  20.8 Gbits/sec
[  5]   8.00-9.00   sec  2.33 GBytes  20.0 Gbits/sec
[  5]   9.00-10.00  sec  2.39 GBytes  20.5 Gbits/sec
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.04  sec  17.0 GBytes  14.5 Gbits/sec   44             sender
[  5]   0.00-10.00  sec  16.7 GBytes  14.4 Gbits/sec                  receiver
