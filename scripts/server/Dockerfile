FROM fredcastillo/zabbix-server:base

RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends chrony \
 && rm -rf /var/lib/apt/lists/*

COPY syslog-recv.py /usr/local/bin/syslog-recv.py
COPY chrony-lab.conf /etc/chrony/chrony-lab.conf
COPY chrony.keys /etc/chrony/chrony-lab.keys
COPY supervisord-v4.conf /etc/supervisor/supervisord-v4.conf

RUN chmod 755 /usr/local/bin/syslog-recv.py \
 && chown root:_chrony /etc/chrony/chrony-lab.keys \
 && chmod 640 /etc/chrony/chrony-lab.keys \
 && printf '\n[include]\nfiles = /etc/supervisor/supervisord-v4.conf\n' >> /etc/supervisor/supervisord.conf
