# Protótipo HTML do PDF — BCI

Este diretório contém o template HTML/CSS que serve de base para a geração do PDF do BCI no app React Native.

## Por que HTML em vez de desenhar o PDF nativo?

Layout tabular do BCI é complexo (21 categorias com códigos numéricos, listas de benefícios, fotos em grid, assinaturas). Resolver isso com bibliotecas de desenho de PDF nativas (`pdf-lib`, `react-native-pdf-lib`) levaria centenas de linhas de código de posicionamento manual. HTML/CSS resolve em uma fração do tempo, tem visualização imediata no navegador durante o desenvolvimento, e a biblioteca `react-native-html-to-pdf` converte para PDF nativo de forma performática.

## Conteúdo

```
prototype-pdf/
├── bci-template.html      # Template completo com dados de exemplo
├── bci-preview.pdf        # PDF renderizado (gerado por render_preview.py)
├── render_preview.py      # Script que converte HTML para PDF via Playwright
└── README.md              # Este arquivo
```

## Como visualizar

### Opção 1: Navegador (mais rápido para iterar layout)

Abra `bci-template.html` no navegador. Use **Ctrl+P** para visualizar como será impresso. O banner amarelo no topo desaparece na visualização de impressão.

### Opção 2: Gerar PDF via Playwright

```bash
pip install playwright
playwright install chromium
python render_preview.py
```

Gera `bci-preview.pdf` que é exatamente o que o app mobile vai produzir.

## Estrutura do template

O template gera **3 páginas A4**:

1. **Página 1 — Identificação e terreno**
   - Cabeçalho institucional (Estado/Município/Título)
   - Linha de cadastro/inscrição/processo
   - Dados do contribuinte
   - Endereço do imóvel
   - Endereço de correspondência
   - Limites do terreno
   - Características físicas (área, testada, taxada)
   - Categorias do terreno (9 grupos: ocupação, bem imóvel, utilização, limitação, uso, situação, topografia, pedologia, benefícios do logradouro)

2. **Página 2 — Edificação**
   - Cabeçalho cadastral compacto (referência cruzada)
   - Descrição e área construída
   - 13 categorias da edificação (ocupação, cobertura, construção, conservação, estrutura, fachada, forro, instalação elétrica, instalação sanitária, piso, posição, revestimento, benefícios na unidade)
   - Fator de localização

3. **Página 3 — Anexos**
   - Cabeçalho cadastral compacto
   - 4 fotos do imóvel em grid 2×2 com legendas
   - 2 assinaturas (vistoriador + proprietário)
   - Rodapé com data e identificação do app

## Como o app vai injetar os dados

No React Native, o template virará uma string com placeholders. A função de geração receberá uma `Vistoria` e substituirá os valores:

```typescript
// src/features/pdf-export/template.ts
export function gerarHtmlBci(v: Vistoria): string {
  return `
    <!DOCTYPE html>
    <html>
    <head>...</head>
    <body>
      ...
      <td class="value">${v.identificacao.cadastro}</td>
      <td class="value">${v.identificacao.inscricaoImobiliaria}</td>
      ...
    </body>
    </html>
  `;
}
```

Para os campos categóricos (que no template estão marcados em amarelo com a classe `marked`), a função renderiza dinamicamente:

```typescript
function renderCategoria(opcoes: Array<{codigo: string, label: string}>, selecionado: string) {
  return opcoes.map(o => `
    <span class="cat-option ${o.codigo === selecionado ? 'marked' : ''}">
      <span class="cat-code">${o.codigo}</span> ${o.label}
    </span>
  `).join('');
}
```

Para as fotos, o app converterá os arquivos em data URLs:

```typescript
const fotoDataUrl = await RNFS.readFile(foto.caminhoArquivo, 'base64');
const html = `<img src="data:image/jpeg;base64,${fotoDataUrl}" />`;
```

Para as assinaturas, basta inserir o base64 já armazenado no banco.

## Decisões de design

**Por que A4 e não US Letter?**
Documento oficial brasileiro. Margens de 8mm mantêm densidade próxima do BCI físico.

**Por que fontes pequenas (7-9pt)?**
O BCI físico tem densidade de informação alta. Fontes menores garantem que tudo cabe sem comprimir colunas. Quem precisar conferir detalhes pode dar zoom no PDF.

**Por que destaque amarelo na opção selecionada (`marked`)?**
Garante que mesmo em impressão preto e branco a opção fica visualmente identificável (a tonalidade vira cinza médio, distinguível das outras opções). Em cor, fica óbvio.

**Por que cabeçalho cadastral compacto se repete nas páginas 2 e 3?**
Rastreabilidade. Se as páginas se separarem fisicamente (impressão e arquivamento), cada folha precisa identificar a qual cadastro pertence.

**Por que 3 páginas em vez de 2?**
Duas páginas comprimiam demais a edificação (13 categorias em meia página). Três páginas mantém densidade legível e dedica espaço adequado às fotos e assinaturas. O BCI físico original também ocupa 2 páginas só de campos — fotos costumam ir em folha anexa.

## Próximos passos

- [ ] Validação visual com o cliente (comparar com BCI físico oficial)
- [ ] Ajustes finos se houver divergências
- [ ] Conversão do HTML para template string em TypeScript
- [ ] Implementação dos helpers de renderização (categorias, fotos, assinaturas)
- [ ] Integração com `react-native-html-to-pdf`
- [ ] Testes em devices Android reais (renderização pode variar entre versões do WebView)

## Limitações conhecidas

- **Acentos em nomes de campos:** alguns acentos vieram do DOCX original com encoding inconsistente; foram normalizados para UTF-8 no template.
- **Códigos faltantes no DOCX original:** o documento da prefeitura tem alguns saltos numéricos (ex: passa de 18 para 20 na lista de pisos). Foram mantidos como estão para fidelidade, mas podem ser questionados ao cliente.
- **`page-break-after: always`** em `.page` força quebra mesmo se a página estiver curta — isso é intencional para manter a estrutura de 3 páginas. Caso queira layout dinâmico (página 3 só aparece se houver fotos), precisa ajustar a lógica no JS antes de gerar o HTML.
