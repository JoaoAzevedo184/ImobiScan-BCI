# Diagrama 1 — Casos de Uso

Visão geral das interações entre o vistoriador (ator principal) e o sistema BCI Mobile, incluindo recursos do device como atores secundários.

## Diagrama

```mermaid
graph LR
    Vistoriador(["👤<br/>Vistoriador"])
    Camera{{"📷 Câmera<br/>(device)"}}
    FS{{"💾 Sistema de arquivos<br/>(device)"}}

    subgraph Sistema["Sistema BCI Mobile"]
        UC1(["Iniciar nova vistoria"])
        UC2(["Preencher formulário"])
        UC3(["Capturar fotos"])
        UC4(["Coletar assinatura"])
        UC5(["Finalizar vistoria"])
        UC6(["Listar vistorias"])
        UC7(["Editar rascunho"])
        UC8(["Duplicar vistoria"])
        UC9(["Gerar PDF"])
        UC10(["Exportar PDF"])
        UC11(["Auto-salvar rascunho"])
        UC12(["Excluir vistoria"])
    end

    Vistoriador --- UC1
    Vistoriador --- UC2
    Vistoriador --- UC3
    Vistoriador --- UC4
    Vistoriador --- UC5
    Vistoriador --- UC6
    Vistoriador --- UC7
    Vistoriador --- UC8
    Vistoriador --- UC10
    Vistoriador --- UC12

    UC5 -.->|«include»| UC4
    UC5 -.->|«include»| UC9
    UC3 --- Camera
    UC10 --- FS

    style Vistoriador fill:#E6F1FB,stroke:#185FA5
    style Sistema fill:#F1EFE8,stroke:#5F5E5A
```

## Especificação dos casos de uso

### UC1 — Iniciar nova vistoria

- **Ator:** Vistoriador
- **Pré-condição:** App aberto na tela de listagem
- **Fluxo principal:**
  1. Vistoriador toca em "Nova vistoria"
  2. Sistema cria registro de Vistoria com status RASCUNHO
  3. Sistema navega para tela de formulário em branco
- **Pós-condição:** Vistoria criada e disponível para preenchimento

### UC2 — Preencher formulário

- **Ator:** Vistoriador
- **Pré-condição:** Vistoria em status RASCUNHO aberta
- **Fluxo principal:**
  1. Vistoriador navega entre as seções (Identificação, Contribuinte, Endereços, Terreno, Edificação)
  2. Vistoriador preenche campos com validação inline
  3. Sistema dispara UC11 (Auto-salvar) a cada mudança
- **Regras:**
  - Campos categóricos exibem código + descrição (ex: `41 - Alvenaria`)
  - Validações de CPF/CNPJ, CEP, datas e e-mail aplicadas no blur do campo

### UC3 — Capturar fotos

- **Ator:** Vistoriador, Câmera (secundário)
- **Pré-condição:** Vistoria aberta
- **Fluxo principal:**
  1. Vistoriador toca em "Adicionar foto"
  2. Sistema abre câmera nativa
  3. Vistoriador captura foto
  4. Sistema comprime imagem (max ~500KB)
  5. Sistema vincula foto à vistoria
- **Regras:**
  - Limite de 4 fotos por vistoria
  - Vistoriador pode adicionar legenda opcional

### UC4 — Coletar assinatura

- **Ator:** Vistoriador
- **Pré-condição:** Formulário preenchido
- **Fluxo principal:**
  1. Sistema apresenta canvas de assinatura
  2. Coleta assinatura do proprietário
  3. Coleta assinatura do vistoriador
- **Regras:** Ambas as assinaturas são obrigatórias para finalização

### UC5 — Finalizar vistoria

- **Ator:** Vistoriador
- **Pré-condição:** Formulário válido e completo
- **Inclui:** UC4, UC9
- **Fluxo principal:**
  1. Sistema valida campos obrigatórios
  2. Sistema solicita assinaturas (UC4)
  3. Sistema gera PDF (UC9)
  4. Sistema atualiza status para FINALIZADA
- **Fluxo alternativo:**
  - 1a. Se houver campos faltando, sistema sinaliza e retorna ao formulário

### UC6 — Listar vistorias

- **Ator:** Vistoriador
- **Fluxo principal:**
  1. Sistema apresenta lista de vistorias salvas
  2. Cada item exibe: número/identificação, contribuinte, data, status (RASCUNHO/FINALIZADA/EXPORTADA)
  3. Vistoriador pode filtrar por status e ordenar por data

### UC7 — Editar rascunho

- **Ator:** Vistoriador
- **Pré-condição:** Vistoria em status RASCUNHO
- **Fluxo principal:** Reabrir vistoria existente para continuar preenchimento

### UC8 — Duplicar vistoria

- **Ator:** Vistoriador
- **Fluxo principal:**
  1. Vistoriador seleciona vistoria existente
  2. Sistema copia dados cadastrais (Identificação parcial, Contribuinte, Endereços) para nova vistoria
  3. Sistema **não copia** fotos, assinaturas e características do imóvel
  4. Nova vistoria criada como RASCUNHO

### UC9 — Gerar PDF

- **Ator:** Sistema
- **Pré-condição:** Vistoria FINALIZADA com assinaturas
- **Fluxo principal:**
  1. Sistema renderiza template HTML do BCI
  2. Sistema injeta dados, fotos (base64) e assinaturas
  3. Sistema converte HTML em PDF de 2 páginas
  4. Sistema armazena PDF localmente

### UC10 — Exportar PDF

- **Ator:** Vistoriador, Sistema de arquivos (secundário)
- **Pré-condição:** PDF gerado
- **Fluxo principal:**
  1. Vistoriador toca em "Exportar"
  2. Sistema abre Share Sheet do Android
  3. Vistoriador escolhe destino (WhatsApp, Drive, e-mail, etc.)
  4. Sistema atualiza status para EXPORTADA

### UC11 — Auto-salvar rascunho

- **Ator:** Sistema (passivo)
- **Disparado por:** UC2
- **Regras:**
  - Debounce de 500ms entre alterações
  - Não salva se não houve mudança real (dirty check)
  - Atualiza campo `atualizadoEm` da Vistoria

### UC12 — Excluir vistoria

- **Ator:** Vistoriador
- **Fluxo principal:**
  1. Vistoriador seleciona vistoria na lista
  2. Sistema exibe confirmação
  3. Sistema remove vistoria, fotos e assinaturas associadas em cascata
- **Regras:** Sem soft delete no MVP — exclusão é definitiva
