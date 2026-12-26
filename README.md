# aws-lab

App mínimo (Flask + PostgreSQL) para praticar AWS: VPC, EC2, RDS, ALB, NAT Gateway, ECR e CodePipeline.

## Rotas

| Rota | Função |
|---|---|
| `/` | Mostra a saudação e o contador de visitas (grava no banco) |
| `/health` | Liveness. Não usa o banco. Use no health check do ALB |
| `/ready` | Readiness. Responde 503 se o banco não responder |

## Variáveis de ambiente

| Variável | Obrigatória | Exemplo |
|---|---|---|
| `DATABASE_URL` | sim | `postgresql://usuario:senha@host:5432/banco` |
| `GREETING` | não | `Olá, AWS!` (troque para ver o deploy funcionando) |
| `LOG_LEVEL` | não | `INFO` |

A porta do container é **8080**.

## Rodar local

```bash
docker compose up --build
curl localhost:8080/health
curl localhost:8080/ready
curl localhost:8080/        # cada chamada soma 1 ao contador
docker compose down -v      # apaga também o banco local
```

## Roteiro de estudo

- [ ] 1. VPC, subnets públicas e privadas, Internet Gateway, route tables
- [ ] 2. NAT Gateway (apague no mesmo dia, o custo é por hora)
- [ ] 3. EC2 rodando o container
- [ ] 4. RDS PostgreSQL em subnet privada
- [ ] 5. ALB apontando para `/health`
- [ ] 6. ECR + CodeBuild (`buildspec.yml`) + CodePipeline
- [ ] 7. CloudWatch Logs e alarme

Não coloque senhas nem chaves no repositório. Use variáveis de ambiente, SSM Parameter Store ou Secrets Manager.
