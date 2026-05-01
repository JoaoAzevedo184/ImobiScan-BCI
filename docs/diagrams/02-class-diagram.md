# Diagrama 2 — Diagrama de Classes (Modelo de Domínio)

Modelo de domínio do BCI baseado na estrutura real do documento da Prefeitura de Caxias-MA. `Vistoria` é o agregado raiz; `Endereco` é Value Object; categorias do BCI são representadas como enums tipados com código numérico do documento original.

## Diagrama

```mermaid
classDiagram
    class Vistoria {
        <<aggregate root>>
        +UUID id
        +string numeroProcesso
        +Date criadoEm
        +Date atualizadoEm
        +StatusVistoria status
        +finalizar() void
        +duplicar() Vistoria
        +exportar() void
    }

    class Identificacao {
        +string cadastro
        +string inscricaoImobiliaria
        +string distrito
        +string zona
        +string quadra
        +string lote
        +Date dataCadastro
    }

    class Contribuinte {
        +string cpfCnpj
        +string nome
        +string rg
        +string nacionalidade
        +Date dataNascimento
        +string estadoCivil
        +string telefoneFixo
        +string celular
        +string email
    }

    class Endereco {
        <<value object>>
        +TipoEndereco tipo
        +string logradouro
        +string numero
        +string bairro
        +string cep
    }

    class Terreno {
        +Limites limites
        +number areaM2
        +number testada
        +number taxada
        +OcupacaoTerreno ocupacao
        +UtilizacaoTerreno utilizacao
        +BemImovel bemImovel
        +Limitacao limitacao
        +UsoImovel usoImovel
        +Situacao situacao
        +Topografia topografia
        +Pedologia pedologia
        +BeneficiosLogradouro beneficios
    }

    class Limites {
        <<value object>>
        +string frente
        +string fundo
        +string lateralDireita
        +string lateralEsquerda
    }

    class Edificacao {
        +OcupacaoEdificacao ocupacao
        +string descricao
        +number areaConstruidaM2
        +Cobertura cobertura
        +Construcao construcao
        +Conservacao conservacao
        +Estrutura estrutura
        +Fachada fachada
        +Forro forro
        +InstalacaoEletrica instalacaoEletrica
        +InstalacaoSanitaria instalacaoSanitaria
        +Piso piso
        +Posicao posicao
        +Revestimento revestimento
        +BeneficiosUnidade beneficios
        +number fatorLocalizacao
    }

    class Foto {
        +UUID id
        +string caminhoArquivo
        +string legenda
        +number ordem
    }

    class Assinatura {
        +TipoAssinatura tipo
        +string imagemBase64
        +Date assinadoEm
    }

    class StatusVistoria {
        <<enumeration>>
        RASCUNHO
        FINALIZADA
        EXPORTADA
    }

    class TipoEndereco {
        <<enumeration>>
        IMOVEL
        CORRESPONDENCIA
    }

    class TipoAssinatura {
        <<enumeration>>
        VISTORIADOR
        PROPRIETARIO
    }

    Vistoria "1" *-- "1" Identificacao
    Vistoria "1" *-- "1" Contribuinte
    Vistoria "1" *-- "1..2" Endereco
    Vistoria "1" *-- "1" Terreno
    Vistoria "1" *-- "1" Edificacao
    Vistoria "1" *-- "0..4" Foto
    Vistoria "1" *-- "0..2" Assinatura
    Terreno *-- Limites
    Vistoria --> StatusVistoria
    Endereco --> TipoEndereco
    Assinatura --> TipoAssinatura
```

## Enums do BCI (códigos do documento original)

Todos os campos categóricos do BCI seguem códigos numéricos fixos. Devem ser mantidos em arquivo único de constantes (`src/domain/enums/bci-codes.ts`) para facilitar manutenção quando a prefeitura atualizar o modelo.

### Características do Terreno

| Enum | Códigos |
|------|---------|
| `OcupacaoTerreno` | 00 Inexistente, 01 Não construído, 02 Ruínas, 04 Em demolição, 05 Const. paralisada, 06 Construído |
| `BemImovel` | 00 Sem informação, 27 Público, 28 Particular, 29 Religioso |
| `UtilizacaoTerreno` | 00 Sem informação, 10 Terreno sem uso, 11 Residencial, 12 Comércio/Serviço, 13 Indústria, 14 Agropecuário |
| `Limitacao` | 00 Sem informação, 01 Cerca/Muro, 02 Sem cerca/muro |
| `UsoImovel` | 00 Sem informação, 30 Alugado/Cedido, 31 Próprio |
| `Situacao` | 00 Sem informação, 07 Esquina/Duas frentes, 08 Uma frente, 09 Encravado/Vila |
| `Topografia` | 00 Sem informação, 21 Plano, 22 Aclive, 23 Declive, 24 Top. irregular |
| `Pedologia` | 00 Sem informação, 15 Alagado, 16 Inundável, 17 Rochoso, 18 Normal, 19 Arenoso, 20 Combinação |
| `BeneficiosLogradouro` | Iluminação pública, Limpeza pública, Coleta de lixo, Água, Esgoto, Galeria pluvial, Rede telefônica (booleanos) |

### Características da Edificação

| Enum | Códigos |
|------|---------|
| `OcupacaoEdificacao` | 00 Sem info, 01 Casa/Sobrado, 02 Apartamento, 03 Telheiro, 04 Galpão, 05 Indústria, 06 Loja, 07 Especial |
| `Cobertura` | 00 Sem info, 27 Palha/Zinco, 28 Fibra de cimento, 29 Telha, 30 Lage, 31 Especial |
| `Construcao` | 00 Sem info, 41 Alvenaria, 42 Taipa, 43 Choça/Barroco, 44 Madeira |
| `Conservacao` | 00 Sem info, 49 Nova/Ótimo, 50 Bom, 51 Regular, 52 Mau |
| `Estrutura` | 00 Sem info, 45 Concreto, 46 Alvenaria, 47 Madeira, 48 Metálica |
| `Fachada` | 00 Sem info, 58 Alinhada, 59 Recuada |
| `Forro` | 00 Sem info, 22 Inexistente, 23 Madeira, 24 Estuque, 25 Lage, 26 Chapas |
| `InstalacaoEletrica` | 00 Sem info, 53 Inexistente, 54 Aparente, 55 Embutida |
| `InstalacaoSanitaria` | 00 Sem info, 32 Inexistente, 33 Externa, 34 Interna, 35 Interna completa, 36 Mais de 1 interna |
| `Piso` | 00 Sem info, 15 Terra batida, 16 Cimento, 17 Cerâmica/Mosaico, 18 Tábuas, 19 Tabo, 20 Material plástico, 21 Especial |
| `Posicao` | 00 Sem info, 37 Isolada, 38 Geminada, 39 Superposta, 40 Conjugada |
| `Revestimento` | 00 Sem info, 08 Sem revestimento, 09 Emboço/Reboco, 10 Óleo, 11 Caiação, 12 Madeira, 13 Cerâmica/Mosaico, 14 Especial |
| `BeneficiosUnidade` | Esgoto, Água, Poço, Energia elétrica, Telefone, Fossa, Coleta de lixo (booleanos) |

## Decisões de modelagem

**Por que `Vistoria` como agregado raiz?**
Tudo que pertence a uma vistoria tem ciclo de vida atrelado a ela — se a vistoria é excluída, fotos, assinaturas e dados associados também desaparecem. Composição (não agregação simples) reflete essa dependência forte.

**Por que `Endereco` é Value Object?**
Não tem identidade própria — dois endereços com mesmos campos são equivalentes. Uma vistoria tem entre 1 e 2 endereços (do imóvel + de correspondência, quando diferentes).

**Por que separar `Terreno` e `Edificacao`?**
O BCI físico tem duas páginas justamente com essa separação. Manter a estrutura paralela facilita renderização do PDF e regras de negócio (ex: terreno sem construção não tem dados de edificação).

**Por que enums com códigos do BCI?**
Os códigos (`27`, `41`, `49` etc.) aparecem **literalmente** no PDF gerado. Manter na estrutura de dados garante fidelidade ao documento e permite renderizar como `"41 - Alvenaria"` no formulário e no PDF.

**Por que `Foto.caminhoArquivo` em vez de base64?**
Imagens em base64 inflam o banco e degradam performance. Salvamos arquivos no filesystem do app e guardamos só o caminho. Para o PDF, lemos e convertemos para base64 só no momento da geração.

**Por que `Assinatura.imagemBase64` (e não arquivo)?**
Assinaturas são pequenas (alguns KB), poucas (máximo 2 por vistoria) e precisam estar disponíveis instantaneamente para o PDF. Base64 inline simplifica.
