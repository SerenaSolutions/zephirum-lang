# Servidor na nuvem — plano free (Oracle Cloud Always Free)

## Por que esta opção
VM real (root, systemd, shell), permanente e gratuita. Limite desde Junho 2026:
**2 OCPU ARM / 12 GB RAM** (o Always Free foi cortado pela metade — fonte:
docs.oracle.com/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm).

## Passo a passo
1. Criar conta em cloud.oracle.com/free (cartão só para verificação; Always Free não cobra).
2. Criar instância: shape **VM.Standard.A1.Flex**, 2 OCPU / 12 GB, imagem Ubuntu 24.04,
   região mais próxima (São Paulo: sa-saopaulo-1 se disponível).
3. Rede: abrir a porta 8765 no Security List (ingress 0.0.0.0/0 TCP 8765).
   Recomendado: NÃO expor directo — usar Cloudflare Tunnel ou Tailscale.
4. Na VM:
   sudo apt update && sudo apt install -y python3 git
   git clone https://github.com/SerenaSolutions/zephirum-lang.git
   cd zephirum-lang && git checkout scientific-kernel/gen1-supervisor
5. Serviço systemd (/etc/systemd/system/mission.service):
   [Unit]
   Description=Mission Control executor
   After=network.target
   [Service]
   Environment=MISSION_TOKEN=COLOQUE_O_TOKEN_AQUI
   ExecStart=/usr/bin/python3 /home/ubuntu/zephirum-lang/prototype/mission_control_server.py --port 8765 --workspace /home/ubuntu
   Restart=always
   User=ubuntu
   [Install]
   WantedBy=multi-user.target
6. sudo systemctl enable --now mission && curl http://127.0.0.1:8765/health

## Segurança (obrigatório)
- MISSION_TOKEN forte; sem ele o servidor não arranca.
- Nível 3 (push main/deploy) continua a devolver needs_approval — o fundador aprova.
- Preferir Cloudflare Tunnel (grátis) em vez de porta aberta: o executor não fica público.
