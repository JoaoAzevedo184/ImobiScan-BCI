# Documento de Requisitos

## Contexto do projeto

Aplicativo Android offline para coleta de dados imobiliários em campo, gerando o **Boletim de Cadastro Imobiliário (BCI)** da Prefeitura Municipal de Caxias-MA em formato PDF, visualmente equivalente ao modelo oficial fornecido.

## Stakeholders

- **Cliente final:** profissional ou empresa contratada para realizar vistorias cadastrais imobiliárias para fins de IPTU
- **Usuário direto:** vistoriador de campo (perfil técnico médio-baixo, uso em aparelhos Android intermediários, conexão instável ou inexistente)
- **Beneficiário do PDF:** Prefeitura Municipal (recebe o BCI gerado pelo app como documento oficial)

## Requisitos funcionais

### RF01 — Cadastro de vistoria
O sistema deve permitir criar, editar, duplicar e excluir vistorias imobiliárias.

### RF02 — Formulário BCI completo
O formulário deve cobrir todas as seções do modelo oficial:
- Cabeçalho cadastral (cadastro, inscrição imobiliária, processo, datas)
- Dados do contribuinte (CPF/CNPJ, RG, contato)
- Endereço do imóvel
- Endereço de correspondência (opcional)
- Limites do terreno (frente, fundo, laterais)
- Características físicas do terreno (área, testada, taxada)
- Categorias do terreno (ocupação, utilização, topografia, pedologia, etc.)
- Benefícios do logradouro (booleanos)
- Características da edificação (ocupação, cobertura, construção, conservação, etc.)
- Benefícios da unidade (booleanos)

### RF03 — Códigos do BCI
Todos os campos categóricos do BCI devem usar os códigos numéricos oficiais do documento (ex: 41 - Alvenaria, 49 - Nova/Ótimo).

### RF04 — Captura de fotos
O sistema deve permitir capturar até 4 fotos por vistoria, com legenda opcional, comprimidas automaticamente para evitar arquivos grandes.

### RF05 — Assinatura digital manuscrita
O sistema deve coletar assinatura manuscrita digitalizada (canvas com toque) do vistoriador e do proprietário antes de finalizar.

### RF06 — Geração de PDF
O sistema deve gerar PDF de duas páginas:
- Página 1: dados cadastrais + características do terreno + características da edificação
- Página 2: fotos + assinaturas + observações

O PDF deve ser **visualmente equivalente** ao modelo oficial, com mesma ordem e nomenclatura de campos (não exige pixel-perfect).

### RF07 — Compartilhamento
O sistema deve permitir compartilhar o PDF gerado via Share Sheet do Android (WhatsApp, Drive, e-mail, etc.).

### RF08 — Auto-save
Ao preencher o formulário, o sistema deve salvar automaticamente as alterações com debounce de 500ms, sem necessidade de ação explícita do usuário.

### RF09 — Listagem e busca
O sistema deve apresentar lista de vistorias salvas com filtro por status (rascunho/finalizada/exportada) e ordenação por data.

### RF10 — Duplicação
O sistema deve permitir duplicar uma vistoria existente, copiando dados cadastrais e do contribuinte mas exigindo novas fotos e assinaturas.

### RF11 — Exportação em lote (bonus, escopo MVP+)
O sistema deve permitir exportar múltiplas vistorias de uma vez como ZIP com PDFs.

## Requisitos não funcionais

### RNF01 — Operação offline total
O app deve funcionar 100% sem internet em qualquer momento.

### RNF02 — Plataforma
- Android 8+ (API 26 mínimo)
- Foco em Android 10+ (a maioria dos devices em campo)

### RNF03 — Performance
- Geração do PDF em até 3 segundos para vistoria completa com 4 fotos
- Listagem responsiva com até 1000 vistorias salvas

### RNF04 — Tamanho do APK
- Máximo 35 MB

### RNF05 — Usabilidade
- Interface adequada para uso em campo (botões grandes, contraste alto, fontes legíveis sob luz solar)
- Mínimo de cliques para tarefas frequentes

### RNF06 — Confiabilidade
- Auto-save garante que nenhum dado é perdido em caso de crash, bateria fraca ou app fechado acidentalmente

### RNF07 — Privacidade e LGPD
- Dados ficam exclusivamente no device
- Tela inicial com aviso simples de privacidade
- Nenhum envio para servidores

### RNF08 — Manutenibilidade
- Código TypeScript com tipagem estrita
- Códigos do BCI centralizados em arquivo único de constantes
- Estrutura de pastas por feature

## Limites do escopo MVP

**Está dentro:**
- App Android nativo (React Native)
- Funcionalidades RF01 a RF10
- Documentação técnica
- APK assinado para instalação direta

**Está fora (fase 2 ou contratação à parte):**
- Versão iOS
- Backend e sincronização entre devices
- Login e gestão de usuários
- Geolocalização automática
- Backup em nuvem
- Painel administrativo web
- Assinatura criptográfica ICP-Brasil

## Critérios de aceite gerais

1. APK instala em devices Android 8+ sem erros
2. Vistoria pode ser preenchida do início ao fim sem internet
3. PDF gerado é visualmente equivalente ao modelo BCI oficial fornecido
4. Auto-save funciona em qualquer momento do preenchimento
5. App suporta pelo menos 100 vistorias salvas sem degradação de performance
6. Compartilhamento abre o Share Sheet do Android com PDF anexado

## Riscos identificados

| Risco | Probabilidade | Impacto | Mitigação |
|-------|---------------|---------|-----------|
| Layout do PDF não bater com o esperado pelo cliente | Média | Alto | Protótipo HTML aprovado antes do desenvolvimento mobile |
| Fotos consumirem muita memória | Média | Médio | Compressão automática para ~500KB |
| Mudanças de escopo no formulário | Média | Médio | Modelo BCI já mapeado em detalhes; novos campos precisam de aditivo |
| Incompatibilidade de libs nativas com Expo | Baixa | Médio | Usar Expo Dev Client ou prebuild se necessário |
