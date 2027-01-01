#!/usr/bin/env bash
# Start Valmora HQ. Usage: lab/up.sh [--servers] [--soc] [--with <group>]...   or   lab/up.sh --restart <device>
#   (no flag)   the network: routers, switch, desktops, the edge and Kali
#   --servers   also dc1, files, web, mail and juice (in step 1, for its web page, and from step 3)
#   --soc       also Wazuh on the SOC network (from step 14; needs about 4 GB more memory)
#   --with G    also a tool group, used only in the steps that need it (see lab/tools/run.sh):
#               netbox, batfish, ids, phish, bloodhound, ir, airt. netbox, batfish, bloodhound and airt don't need the lab running.
#   --restart D restart one device, such as br1-rtr, and keep its cables (docker restart would unplug them)
set -euo pipefail
cd "$(dirname "$0")"
CLAB_IMAGE="ghcr.io/srl-labs/clab:0.83.0"
ROOT="$(cd .. && pwd)"   # the fork's root: Kali's bind (../evidence-kali) lives outside lab/, so containerlab must see it too
clab() {  # containerlab runs from its own container image, so nothing is installed on your computer
  docker run --rm --privileged --network host --pid host \
    -v /var/run/docker.sock:/var/run/docker.sock -v /var/run/netns:/var/run/netns \
    -v "$ROOT":"$ROOT" -w "$PWD" "$CLAB_IMAGE" containerlab "$@"
}
SERVERS=0; SOC=0; LAB=1; WITH=(); RESTART=
while [ $# -gt 0 ]; do
  case "$1" in
    --servers) SERVERS=1 ;;
    --soc) SOC=1 ;;
    --with) shift; WITH+=("${1:-}") ;;
    --restart) shift; RESTART="${1:-}"; [ -n "$RESTART" ] || { echo "Name one device, for example: lab/up.sh --restart br1-rtr"; exit 1; } ;;
    *) echo "Unknown option: $1 (use --servers, --soc, --with <group> and --restart <device>)"; exit 1 ;;
  esac
  shift
done
if [ -n "$RESTART" ]; then
  clab restart -t valmora.clab.yml --node "$RESTART"
  case "$RESTART" in hq-sw*) docker exec "clab-valmora-$RESTART" sh /etc/switch/apply.sh ;; esac
  exit 0
fi
# Tools on their own (lab/up.sh --with netbox), or added to a running lab, don't restart the lab.
if [ "$SERVERS$SOC" = "00" ] && [ ${#WITH[@]} -gt 0 ]; then
  LAB=0
  for g in ${WITH[@]+"${WITH[@]}"}; do case "$g" in netbox|batfish|airt|bloodhound) ;; *) LAB=1 ;; esac; done
  # The lab is already up: just add the tools, without restarting it.
  docker ps --format '{{.Names}}' | grep -qx clab-valmora-hq-rtr && LAB=0
fi
if [ "$LAB" = 0 ]; then
  for g in ${WITH[@]+"${WITH[@]}"}; do tools/run.sh up "$g"; done
  exit 0
fi
# The SOC network is internal: Docker gives it no route out.
docker network inspect valmora-soc >/dev/null 2>&1 || \
  docker network create --internal --subnet 10.67.0.0/24 valmora-soc >/dev/null
mkdir -p ../evidence-kali secrets
# The devices to start come from valmora.clab.yml, by their group label, so a device you add there starts too.
# "nodes network" and "nodes servers" list a group; "nodes none" lists the devices in neither, which would not start.
nodes() {
  awk -v g="$1" -v q="[\"']?" '
    /^  links:/ { exit } /^  nodes:/ { on = 1; next } !on || /^ *#/ { next }
    /^    [^ #][^:]*:/ { if (g == "none" && n && !ok) print n; n = $1; gsub(/[:"\r]/, "", n); ok = 0 }
    n && $0 ~ ("group" q ": *" q "(network|servers)" q "([ ,}\r]|$)") { ok = 1 }
    n && g != "none" && $0 ~ ("group" q ": *" q g q "([ ,}\r]|$)") { print n }
    END { if (g == "none" && n && !ok) print n }' valmora.clab.yml | paste -sd, -
}
SKIPPED="$(nodes none)"
[ -z "$SKIPPED" ] || echo "WARNING: not started, because valmora.clab.yml gives them no group label (network or servers): $SKIPPED"
FILTER="$(nodes network)"
[ "$SERVERS" = 1 ] && FILTER="$FILTER,$(nodes servers)"
clab deploy -t valmora.clab.yml --reconfigure --node-filter "$FILTER"
# Each router reads its saved configuration (lab/configs/<router>/frr.conf, mounted as /etc/frr) when it starts,
# and vtysh "write file" saves back to the same file. Each switch's saved configuration (lab/configs/<switch>/apply.sh, mounted as /etc/switch) is applied here:
for s in $(docker ps --filter "label=containerlab=valmora" --filter "label=role=switch" --format '{{.Names}}'); do
  docker exec "$s" sh /etc/switch/apply.sh || echo "WARNING: $s: its saved configuration (apply.sh) failed"
done
# Every router makes its own SSH host keys. With shared keys, whoever copies one could pretend to be any router.
for r in $(docker ps --filter "label=containerlab=valmora" --filter "label=role=router" --format '{{.Names}}'); do
  docker exec "$r" sh -c 'rm -f /etc/ssh/ssh_host_*; ssh-keygen -A >/dev/null'
done
if [ "$SERVERS" = 1 ]; then
  echo "Server hardware (MAC) addresses, for your DHCP reservations (step 13):"
  for s in dc1 files web mail juice; do
    printf '  %-6s %s\n' "$s" "$(docker exec "clab-valmora-$s" cat /sys/class/net/eth1/address 2>/dev/null || echo '?')"
  done
fi
if [ "$SOC" = 1 ]; then
  (cd soc && ./soc-up.sh)
fi
for g in ${WITH[@]+"${WITH[@]}"}; do tools/run.sh up "$g"; done
./status.sh
