"""Validación local de vínculos y coherencia básica del plan; no prueba equipos."""
from pathlib import Path
from urllib.parse import unquote
import hashlib
import ipaddress as ip
import json
import re

root = Path(__file__).resolve().parents[1]
errors = []
for p in root.rglob('*.md'):
    if '.git' in p.parts:
        continue
    text = p.read_text(encoding='utf8')
    for target in re.findall(r'\]\(([^)]+)\)', text):
        if target.startswith(('https:', 'http:', 'mailto:', '#')):
            continue
        local = unquote(target.split('#')[0])
        if local and not (p.parent / local).exists():
            errors.append(f'Enlace inexistente: {p.relative_to(root)} -> {target}')
    if re.search(r'ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|-----BEGIN .*PRIVATE KEY', text):
        errors.append(f'Posible secreto: {p.relative_to(root)}')

plan = json.loads((root/'config/plan-red.json').read_text(encoding='utf8'))
nets = {name: ip.ip_network(cidr) for name, cidr in plan['segmentos'].items()}
for a, na in nets.items():
    for b, nb in nets.items():
        if a != b and na.overlaps(nb):
            errors.append(f'Subredes superpuestas: {a}, {b}')
seen = set()
for name, cidr in plan['interfaces'].items():
    interface = ip.ip_interface(cidr)
    if interface.ip in seen:
        errors.append(f'IP repetida: {name}')
    seen.add(interface.ip)
    if interface.ip in (interface.network.network_address, interface.network.broadcast_address):
        errors.append(f'IP no utilizable: {name}')
    if interface.network not in nets.values():
        errors.append(f'Interfaz fuera de segmentos: {name}')
for name, scope in plan['dhcp'].items():
    first, last = ip.ip_address(scope['inicio']), ip.ip_address(scope['fin'])
    if first not in nets[name] or last not in nets[name] or first > last:
        errors.append(f'Pool inválido: {name}')
    if any(first <= address <= last for address in seen):
        errors.append(f'Pool incluye IP fija: {name}')
    if ip.ip_address(scope['gateway']) not in nets[name]:
        errors.append(f'Gateway fuera de ámbito: {name}')
if plan['cables_en_uso'] is not None or plan['cables_base_esperados_con_SW_SOP'] != 5 or plan['internet'] or plan['nat_entre_lans']:
    errors.append('Plan distinto del diseño seleccionado')
if set(nets) != {'administracion', 'soporte'}:
    errors.append('La prueba R-01 requiere exactamente dos segmentos')
if plan['interfaces'].get('R-01-WAN') != '192.168.50.1/26' or plan['interfaces'].get('R-01-LAN') != '192.168.50.65/26':
    errors.append('Interfaces R-01 incoherentes')
if plan['validacion']['G1'] != 'pendiente':
    errors.append('G1 conserva pendientes de tabla efectiva/gateway WAN')
if plan['validacion']['G2'] != 'clientes_y_moviles_probados_conflicto_recuperado_seguimiento_pendiente':
    errors.append('G2 debe conservar el seguimiento del incidente y anexos pendientes')
evidence = root / plan['validacion']['evidencia_servicios']
if not evidence.is_file() or plan['validacion'].get('DORA') != ['Discover', 'Offer', 'Request', 'ACK']:
    errors.append('Falta evidencia revisada DORA/servicios')
if plan['validacion'].get('giaddr_observado') != '192.168.50.65':
    errors.append('giaddr observado no identifica Soporte')
for sector, scope in plan['dhcp'].items():
    if scope.get('estado_observado') != 'Active':
        errors.append(f'Estado DHCP desactualizado: {sector}')
for cliente, sector in [('PC-ADM', 'administracion'), ('PC-SOP-temporal', 'soporte')]:
    lease = ip.ip_interface(plan['leases_observados'][cliente])
    scope = plan['dhcp'][sector]
    if lease.network != nets[sector] or not ip.ip_address(scope['inicio']) <= lease.ip <= ip.ip_address(scope['fin']):
        errors.append(f'Concesion fuera de ambito: {cliente}')
pdf = root/'consigna/TFI-Redes-2026.pdf'
if hashlib.sha256(pdf.read_bytes()).hexdigest() != 'a34798c82e292025a1b6c62512e62feb688a7e18d3003e7a9bfa684232f75818':
    errors.append('El PDF difiere del original registrado')
image = root/'docs/diagramas/topologia-r01.svg'
if not image.is_file() or image.stat().st_size < 1000:
    errors.append('Falta la imagen seleccionada')
if errors:
    raise SystemExit('\n'.join(errors))
print('OK: vínculos, subredes, IP, pools, PDF e imagen. No valida hardware ni secretos en binarios.')
