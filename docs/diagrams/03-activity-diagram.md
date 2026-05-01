# Diagrama 3 — Diagrama de Atividades (Fluxo Principal)

Fluxo desde abrir o app até exportar o PDF. Mostra os pontos de decisão, a regra de auto-save em paralelo com o preenchimento, e as transições de estado da Vistoria.

## Diagrama

```mermaid
flowchart TD
    Start([●]) --> Abrir[Abrir app]
    Abrir --> Listar[Listar vistorias salvas]
    Listar --> Decisao{Nova ou existente?}

    Decisao -->|nova| CriaR[Criar rascunho]
    Decisao -->|existente| CarrR[Carregar rascunho]

    CriaR --> Form
    CarrR --> Form

    Form[Preencher formulário BCI<br/><i>identificação, contribuinte,<br/>terreno, edificação</i>]
    Form -.->|debounce 500ms| AutoSave[(Auto-salvar)]
    AutoSave -.-> Form

    Form --> Fotos[Capturar fotos até 4]
    Fotos --> Sign[Coletar assinaturas]
    Sign --> Valida{Campos<br/>obrigatórios<br/>ok?}

    Valida -->|não| Form
    Valida -->|sim| MarkF[Marcar como FINALIZADA]
    MarkF --> GenPDF[Gerar PDF<br/>2 páginas, layout fiel]
    GenPDF --> Export[Exportar via Share Sheet]
    Export --> MarkE[Marcar como EXPORTADA]
    MarkE --> End([◉])

    classDef state fill:#EEEDFE,stroke:#534AB7
    classDef action fill:#E6F1FB,stroke:#185FA5
    classDef pdf fill:#FAEEDA,stroke:#854F0B
    classDef bg fill:#FAECE7,stroke:#993C1D

    class CriaR,MarkF,MarkE state
    class Form,Fotos,Sign,Listar,Abrir action
    class GenPDF,Export pdf
    class AutoSave bg
```

## Estados da Vistoria

```mermaid
stateDiagram-v2
    [*] --> RASCUNHO : criar nova
    RASCUNHO --> RASCUNHO : preencher / auto-save
    RASCUNHO --> FINALIZADA : validar + assinar
    FINALIZADA --> EXPORTADA : gerar e compartilhar PDF
    FINALIZADA --> RASCUNHO : reabrir para edição
    EXPORTADA --> [*]
    RASCUNHO --> [*] : excluir
    FINALIZADA --> [*] : excluir
    EXPORTADA --> [*] : excluir
```

## Regras importantes do fluxo

### Auto-save

- Roda em paralelo com o preenchimento (assíncrono, não bloqueia UI)
- Debounce de 500ms desde a última alteração
- Dirty check: não dispara se o valor não mudou
- Atualiza apenas campo `atualizadoEm` da Vistoria

### Validação antes de finalizar

Campos obrigatórios para passar do estado RASCUNHO para FINALIZADA:

- **Identificação:** cadastro, inscrição imobiliária, distrito, quadra, lote
- **Contribuinte:** CPF/CNPJ válido, nome
- **Endereço do imóvel:** logradouro, número, bairro, CEP
- **Pelo menos 1 foto** capturada
- **Ambas as assinaturas** (vistoriador + proprietário)

### Geração do PDF

- Disparada automaticamente após FINALIZADA
- Renderiza HTML template → PDF via `react-native-html-to-pdf`
- 2 páginas: página 1 (dados + características) e página 2 (fotos + assinaturas)
- Salva em diretório local do app: `<DocumentsDir>/vistorias/<id>.pdf`

### Reabertura para edição

Vistoria FINALIZADA pode ser reaberta — volta ao estado RASCUNHO e perde as assinaturas (precisa coletar novamente). Vistoria EXPORTADA também pode, mas com aviso ao usuário (PDF anterior fica obsoleto).

### Exclusão

- Disponível em qualquer estado
- Cascateia para Fotos e Assinaturas (filesystem + DB)
- Sem soft delete no MVP — exclusão é definitiva

## Decisões de fluxo

**Por que validar só no final, não a cada seção?**
Vistoria de campo é caótica — vistoriador pode pular seção, voltar, completar fora de ordem. Validação só na finalização permite trabalhar com fluxo natural. O auto-save garante que nada se perde.

**Por que assinatura no fim do fluxo?**
Proprietário precisa estar presente para assinar. Coletar antes do PDF garante que tudo o que for assinado é o que vai constar no documento final.

**Por que dois estados pós-preenchimento (FINALIZADA vs EXPORTADA)?**
Vistoriador pode finalizar e exportar mais tarde (ex: sem internet/sinal pra WhatsApp na hora). FINALIZADA significa "pronto pra exportar"; EXPORTADA significa "já saiu do device pelo menos uma vez".
