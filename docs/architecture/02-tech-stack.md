# Stack Técnica e Arquitetura

## Visão geral

Aplicativo React Native nativo Android para coleta de dados imobiliários em campo, totalmente offline, com geração de PDF idêntico ao modelo BCI da Prefeitura Municipal de Caxias-MA.

## Stack

### Core

- **React Native 0.74+** (com TypeScript)
- **Expo SDK 51+** ou **React Native CLI** (decidir conforme conforto — Expo simplifica build, RN CLI dá mais controle sobre dependências nativas)
- **TypeScript 5+** estrito (`strict: true` no tsconfig)

### Persistência

- **WatermelonDB** — banco reativo orientado a SQLite, com observabilidade nativa para auto-save
- **Schema versionado** com migrações automáticas

### Formulários e validação

- **react-hook-form** — gerenciamento de estado do formulário com performance otimizada
- **zod** — schemas de validação tipados, integrados ao react-hook-form via `@hookform/resolvers`

### Câmera e fotos

- **react-native-vision-camera** — captura de fotos com performance nativa
- **react-native-image-resizer** — compressão automática de imagens (target ~500KB)
- **@react-native-async-storage/async-storage** — não usado para dados, apenas para preferências de UI

### Assinatura

- **react-native-signature-canvas** — canvas de assinatura que retorna PNG/base64

### Geração de PDF

- **react-native-html-to-pdf** — converte HTML/CSS para PDF nativo
- **HTML template** mantido em `src/features/pdf-export/template.ts` como string template

### Compartilhamento

- **react-native-share** — abre o Share Sheet nativo do Android

### Navegação

- **@react-navigation/native** com `@react-navigation/native-stack` — stack navigation simples

### Estado global

- **zustand** — store leve para estado fora do formulário (ex: filtros da listagem)

### Linting e formatação

- **ESLint** com config do RN + plugin TypeScript
- **Prettier**

### Testes (pós-MVP)

- **Jest** + **React Native Testing Library** para unit tests do domínio e dos repositórios
- **Detox** para e2e (opcional, fora do escopo MVP)

## Estrutura de pastas

```
src/
├── domain/
│   ├── entities/              # Tipos de domínio (Vistoria, Identificacao, etc.)
│   ├── enums/
│   │   └── bci-codes.ts       # Todos os enums com código + label do BCI
│   ├── value-objects/         # Endereco, Limites
│   └── validation/            # Schemas Zod
│
├── data/
│   ├── schema.ts              # Schema do WatermelonDB
│   ├── database.ts            # Instância do banco
│   ├── models/                # Modelos do WatermelonDB
│   │   ├── Vistoria.ts
│   │   ├── Endereco.ts
│   │   ├── Foto.ts
│   │   └── Assinatura.ts
│   └── repositories/          # Camada de acesso (encapsula queries)
│
├── features/
│   ├── vistoria-list/         # Tela de listagem
│   │   ├── VistoriaListScreen.tsx
│   │   ├── VistoriaListItem.tsx
│   │   └── useVistoriaList.ts
│   │
│   ├── vistoria-form/         # Telas do formulário
│   │   ├── VistoriaFormScreen.tsx
│   │   ├── sections/          # Componentes por seção do BCI
│   │   │   ├── IdentificacaoSection.tsx
│   │   │   ├── ContribuinteSection.tsx
│   │   │   ├── EnderecoSection.tsx
│   │   │   ├── TerrenoSection.tsx
│   │   │   ├── EdificacaoSection.tsx
│   │   │   ├── FotosSection.tsx
│   │   │   └── AssinaturaSection.tsx
│   │   └── useAutoSave.ts
│   │
│   └── pdf-export/
│       ├── template.ts        # HTML do BCI
│       ├── generatePdf.ts     # Função que renderiza e gera o arquivo
│       └── exportPdf.ts       # Abre Share Sheet
│
├── shared/
│   ├── components/            # Botões, Inputs, Modais, Selectors
│   ├── hooks/
│   ├── utils/
│   └── theme/
│
└── navigation/
    └── RootNavigator.tsx
```

## Camadas

```
┌─────────────────────────────────────────────┐
│  UI (features/*)                            │
│  React components, screens, navigation      │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│  Repositories (data/repositories/*)         │
│  Encapsulam queries do WatermelonDB         │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│  Models (data/models/*)                     │
│  Entidades reativas do WatermelonDB         │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│  SQLite (gerenciado pelo WatermelonDB)      │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│  Domain (domain/*)                          │
│  Tipos puros, enums, validações Zod         │
│  Sem dependências de UI ou DB               │
└─────────────────────────────────────────────┘
```

A camada `domain` não conhece WatermelonDB nem React. Os modelos do banco mapeiam para entidades de domínio quando necessário (no PDF, por exemplo). Isso permite testar regras de negócio sem subir banco.

## Decisões importantes

**Por que React Native em vez de Flutter?**
Decisão do desenvolvedor (preferência por TypeScript/JS e ecossistema React).

**Por que WatermelonDB em vez de SQLite cru?**
Reatividade nativa elimina boilerplate de re-renderizar componentes quando dados mudam. Crítico para UX de auto-save.

**Por que html-to-pdf em vez de pdf-lib nativo?**
Layout do BCI é tabular complexo. HTML/CSS resolve em horas o que tomaria dias com APIs de desenho de PDF. Performance é suficiente para 2 páginas com 4 fotos.

**Por que Expo (sugerido)?**
Build local simplificado, sem precisar configurar Android Studio profundamente. Trade-off: algumas libs nativas (Vision Camera) requerem `expo-dev-client` ou prebuild. Avaliar no início.

**Por que zustand em vez de Context/Redux?**
Estado global é mínimo (filtros, preferências). Zustand resolve em 10 linhas o que Redux precisaria de 50.

## Requisitos não funcionais alvo

- **Android mínimo:** 8.0 (API 26)
- **Android alvo:** 13+ (API 33)
- **Tamanho do APK:** < 35 MB
- **Tempo de geração do PDF:** < 3 segundos (vistoria completa com 4 fotos)
- **Funcionamento offline:** 100% — nenhuma feature depende de rede
- **LGPD:** dados ficam exclusivamente no device; tela inicial com aviso de privacidade
