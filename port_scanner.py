import socket
from common_ports import ports_and_services


def get_open_ports(target, port_range, verbose=False):
    open_ports = []

    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        if target[0].isdigit():
            return "Error: Invalid IP address"
        return "Error: Invalid hostname"

    for port in range(port_range[0], port_range[1] + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        try:
            if s.connect_ex((ip, port)) == 0:
                open_ports.append(port)
        finally:
            s.close()

    if not verbose:
        return open_ports

    if target == ip:
        try:
            hostname = socket.gethostbyaddr(ip)[0]
        except (socket.herror, socket.gaierror):
            hostname = None
        if hostname:
            header = f"Open ports for {hostname} ({ip})"
        else:
            header = f"Open ports for {ip}"
    else:
        header = f"Open ports for {target} ({ip})"

    lines = [header, f"{'PORT':<9}SERVICE"]
    for port in open_ports:
        service = ports_and_services.get(port, "unknown")
        lines.append(f"{port:<9}{service}")
    return "\n".join(lines)
