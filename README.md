# ImobiScan BCI

Aplicativo Android offline para coleta de dados imobiliários em campo com geração do **Boletim de Cadastro Imobiliário (BCI)** em PDF, baseado no modelo oficial da Prefeitura Municipal de Caxias-MA.

> **Status:** Planejamento técnico concluído. Em fase de prototipação do PDF.

## Sobre o projeto

Vistoriadores cadastrais imobiliários trabalham em campo, frequentemente em regiões com cobertura de internet limitada ou inexistente. Este app resolve essa realidade oferecendo:

- Preenchimento estruturado do BCI seguindo exatamente os campos e códigos do documento oficial
- Captura de fotos do imóvel diretamente pelo celular
- Coleta de assinatura manuscrita digitalizada (vistoriador + proprietário)
- Geração de PDF visualmente equivalente ao modelo da prefeitura
- Compartilhamento via WhatsApp, e-mail, Drive ou qualquer app compatível
- Operação 100% offline, com auto-save automático

## Stack

- **React Native** + **TypeScript**
- **WatermelonDB** para persistência local reativa
- **react-hook-form** + **zod** para formulários e validação
- **react-native-vision-camera** para captura de fotos
- **react-native-signature-canvas** para assinaturas
- **react-native-html-to-pdf** para geração do PDF
- **react-native-share** para exportação

Detalhes completos em [`docs/architecture/02-tech-stack.md`](docs/architecture/02-tech-stack.md).

## Estrutura do repositório

```
.
├── README.md
├── docs/
│   ├── REQUIREMENTS.md              # Requisitos funcionais e não funcionais
│   ├── diagrams/
│   │   ├── 01-use-cases.md          # Diagrama de casos de uso
│   │   ├── 02-class-diagram.md      # Modelo de domínio
│   │   └── 03-activity-diagram.md   # Fluxo principal e estados
│   └── architecture/
│       ├── 01-database-schema.md    # Schema do WatermelonDB
│       └── 02-tech-stack.md         # Stack e estrutura de pastas
└── prototype-pdf/                   # Protótipo HTML do BCI
    ├── bci-template.html            # Template do PDF
    └── README.md                    # Como visualizar e ajustar
```

## Como navegar a documentação

1. Comece em [`docs/REQUIREMENTS.md`](docs/REQUIREMENTS.md) para entender o que o app precisa fazer
2. Veja os [diagramas UML](docs/diagrams/) para entender atores, modelo de domínio e fluxo
3. Consulte [`docs/architecture/`](docs/architecture/) para decisões técnicas e schema do banco

## Funcionalidades do MVP

| Funcionalidade | Status |
|----------------|--------|
| Cadastro de vistoria | Planejado |
| Formulário BCI completo | Planejado |
| Captura de fotos (até 4) | Planejado |
| Assinatura manuscrita | Planejado |
| Geração de PDF | Em prototipação |
| Compartilhamento via Share Sheet | Planejado |
| Auto-save | Planejado |
| Listagem com filtros | Planejado |
| Duplicar vistoria | Planejado |

## Roadmap

### Fase 1 — Documentação e prototipação (atual)
- [x] Levantamento de requisitos
- [x] Diagramas UML (casos de uso, classes, atividades)
- [x] Definição da stack
- [x] Schema do banco
- [ ] Protótipo HTML do PDF aprovado pelo cliente

### Fase 2 — Setup e domínio
- [ ] Setup do projeto React Native
- [ ] Configuração do WatermelonDB
- [ ] Implementação dos enums do BCI
- [ ] Repositórios e modelos

### Fase 3 — Telas
- [ ] Listagem de vistorias
- [ ] Formulário com seções
- [ ] Captura de fotos
- [ ] Canvas de assinatura

### Fase 4 — Integração e exportação
- [ ] Auto-save funcional
- [ ] Geração de PDF a partir do template HTML
- [ ] Compartilhamento

### Fase 5 — Polish e entrega
- [ ] Testes em devices reais
- [ ] Ajustes de UX em campo
- [ ] Build e assinatura do APK
- [ ] Documentação de uso para o cliente

## Decisões registradas

- **Sem backend, sem login** — dados ficam só no device. Privacidade simplificada e sem custo de infraestrutura.
- **Sem geolocalização no MVP** — pode entrar em fase 2 sob contrato adicional.
- **Sem múltiplos vistoriadores no mesmo APK** — cada vistoriador instala sua cópia.
- **PDF "visualmente equivalente"**, não pixel-perfect — concordado com o cliente.
- **Assinatura manuscrita digitalizada**, não ICP-Brasil — concordado com o cliente.
- **Repositório de código permanece com o desenvolvedor** após entrega.

## Licença e uso

Projeto desenvolvido como freelance. Direitos de uso do binário concedidos ao cliente conforme contrato. Código fonte de propriedade do desenvolvedor.

## Autor

Desenvolvido por João Victor.
GitHub: [github.com/JoaoAzevedo184](https://github.com/JoaoAzevedo184)