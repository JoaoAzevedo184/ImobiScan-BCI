# Schema do Banco de Dados — WatermelonDB

WatermelonDB foi escolhido por três motivos: reatividade nativa (perfeito pro auto-save com observabilidade automática), performance em listas grandes (lazy loading) e suporte first-class a relacionamentos. Os dados ficam em SQLite por baixo dos panos, mas a API é orientada a objetos.

## Decisões de modelagem

WatermelonDB usa schema flat (não suporta JSON aninhado nativo), então estruturas como `Limites` e `Endereco` são desnormalizadas em colunas da tabela `vistorias` quando há cardinalidade 1:1, ou viram tabelas próprias quando há cardinalidade variável.

### Estratégia adotada

- **`Identificacao`, `Contribuinte`, `Terreno`, `Edificacao`** → desnormalizados em colunas da tabela `vistorias` (todos têm cardinalidade 1:1 e nunca existem fora de uma Vistoria)
- **`Endereco`** → tabela própria (cardinalidade 1..2)
- **`Foto`** → tabela própria (cardinalidade 0..4)
- **`Assinatura`** → tabela própria (cardinalidade 0..2)
- **`Limites`** (frente, fundo, lat. direita, lat. esquerda) → 4 colunas string em `vistorias`
- **Booleanos de benefícios do logradouro e da unidade** → colunas booleanas em `vistorias` (são poucos e fixos)

Essa abordagem evita JOINs desnecessários para o caso comum (ler uma vistoria inteira) sem perder integridade.

## Schema (`src/data/schema.ts`)

```typescript
import { appSchema, tableSchema } from '@nozbe/watermelondb';

export const schema = appSchema({
  version: 1,
  tables: [
    tableSchema({
      name: 'vistorias',
      columns: [
        // Metadados
        { name: 'numero_processo', type: 'string', isOptional: true },
        { name: 'status', type: 'string' }, // RASCUNHO | FINALIZADA | EXPORTADA
        { name: 'criado_em', type: 'number' },
        { name: 'atualizado_em', type: 'number' },

        // Identificação (página 1 do BCI)
        { name: 'cadastro', type: 'string', isOptional: true },
        { name: 'inscricao_imobiliaria', type: 'string', isOptional: true },
        { name: 'distrito', type: 'string', isOptional: true },
        { name: 'zona', type: 'string', isOptional: true },
        { name: 'quadra', type: 'string', isOptional: true },
        { name: 'lote', type: 'string', isOptional: true },
        { name: 'data_cadastro', type: 'number', isOptional: true },

        // Contribuinte
        { name: 'cpf_cnpj', type: 'string', isOptional: true },
        { name: 'nome_contribuinte', type: 'string', isOptional: true },
        { name: 'rg', type: 'string', isOptional: true },
        { name: 'nacionalidade', type: 'string', isOptional: true },
        { name: 'data_nascimento', type: 'number', isOptional: true },
        { name: 'estado_civil', type: 'string', isOptional: true },
        { name: 'telefone_fixo', type: 'string', isOptional: true },
        { name: 'celular', type: 'string', isOptional: true },
        { name: 'email', type: 'string', isOptional: true },

        // Limites do terreno
        { name: 'limite_frente', type: 'string', isOptional: true },
        { name: 'limite_fundo', type: 'string', isOptional: true },
        { name: 'limite_lateral_direita', type: 'string', isOptional: true },
        { name: 'limite_lateral_esquerda', type: 'string', isOptional: true },

        // Características físicas do terreno
        { name: 'area_m2', type: 'number', isOptional: true },
        { name: 'testada', type: 'number', isOptional: true },
        { name: 'taxada', type: 'number', isOptional: true },

        // Categorias do terreno (códigos do BCI)
        { name: 'cod_ocupacao_terreno', type: 'string', isOptional: true },
        { name: 'cod_bem_imovel', type: 'string', isOptional: true },
        { name: 'cod_utilizacao_terreno', type: 'string', isOptional: true },
        { name: 'cod_limitacao', type: 'string', isOptional: true },
        { name: 'cod_uso_imovel', type: 'string', isOptional: true },
        { name: 'cod_situacao', type: 'string', isOptional: true },
        { name: 'cod_topografia', type: 'string', isOptional: true },
        { name: 'cod_pedologia', type: 'string', isOptional: true },

        // Benefícios do logradouro (booleanos)
        { name: 'ben_log_iluminacao', type: 'boolean' },
        { name: 'ben_log_limpeza', type: 'boolean' },
        { name: 'ben_log_coleta_lixo', type: 'boolean' },
        { name: 'ben_log_agua', type: 'boolean' },
        { name: 'ben_log_esgoto', type: 'boolean' },
        { name: 'ben_log_galeria_pluvial', type: 'boolean' },
        { name: 'ben_log_rede_telefonica', type: 'boolean' },

        // Edificação - dados livres
        { name: 'descricao_imovel', type: 'string', isOptional: true },
        { name: 'area_construida_m2', type: 'number', isOptional: true },
        { name: 'fator_localizacao', type: 'number', isOptional: true },

        // Edificação - categorias (códigos do BCI)
        { name: 'cod_ocupacao_edif', type: 'string', isOptional: true },
        { name: 'cod_cobertura', type: 'string', isOptional: true },
        { name: 'cod_construcao', type: 'string', isOptional: true },
        { name: 'cod_conservacao', type: 'string', isOptional: true },
        { name: 'cod_estrutura', type: 'string', isOptional: true },
        { name: 'cod_fachada', type: 'string', isOptional: true },
        { name: 'cod_forro', type: 'string', isOptional: true },
        { name: 'cod_inst_eletrica', type: 'string', isOptional: true },
        { name: 'cod_inst_sanitaria', type: 'string', isOptional: true },
        { name: 'cod_piso', type: 'string', isOptional: true },
        { name: 'cod_posicao', type: 'string', isOptional: true },
        { name: 'cod_revestimento', type: 'string', isOptional: true },

        // Benefícios na unidade (booleanos)
        { name: 'ben_un_esgoto', type: 'boolean' },
        { name: 'ben_un_agua', type: 'boolean' },
        { name: 'ben_un_poco', type: 'boolean' },
        { name: 'ben_un_energia', type: 'boolean' },
        { name: 'ben_un_telefone', type: 'boolean' },
        { name: 'ben_un_fossa', type: 'boolean' },
        { name: 'ben_un_coleta_lixo', type: 'boolean' },
      ],
    }),

    tableSchema({
      name: 'enderecos',
      columns: [
        { name: 'vistoria_id', type: 'string', isIndexed: true },
        { name: 'tipo', type: 'string' }, // IMOVEL | CORRESPONDENCIA
        { name: 'logradouro', type: 'string', isOptional: true },
        { name: 'numero', type: 'string', isOptional: true },
        { name: 'bairro', type: 'string', isOptional: true },
        { name: 'cep', type: 'string', isOptional: true },
      ],
    }),

    tableSchema({
      name: 'fotos',
      columns: [
        { name: 'vistoria_id', type: 'string', isIndexed: true },
        { name: 'caminho_arquivo', type: 'string' },
        { name: 'legenda', type: 'string', isOptional: true },
        { name: 'ordem', type: 'number' },
        { name: 'criado_em', type: 'number' },
      ],
    }),

    tableSchema({
      name: 'assinaturas',
      columns: [
        { name: 'vistoria_id', type: 'string', isIndexed: true },
        { name: 'tipo', type: 'string' }, // VISTORIADOR | PROPRIETARIO
        { name: 'imagem_base64', type: 'string' },
        { name: 'assinado_em', type: 'number' },
      ],
    }),
  ],
});
```

## Modelos (`src/data/models/`)

### `Vistoria.ts`

```typescript
import { Model } from '@nozbe/watermelondb';
import { field, date, children, writer, lazy } from '@nozbe/watermelondb/decorators';

export class Vistoria extends Model {
  static table = 'vistorias';
  static associations = {
    enderecos: { type: 'has_many', foreignKey: 'vistoria_id' },
    fotos: { type: 'has_many', foreignKey: 'vistoria_id' },
    assinaturas: { type: 'has_many', foreignKey: 'vistoria_id' },
  };

  @field('numero_processo') numeroProcesso!: string;
  @field('status') status!: 'RASCUNHO' | 'FINALIZADA' | 'EXPORTADA';
  @date('criado_em') criadoEm!: Date;
  @date('atualizado_em') atualizadoEm!: Date;

  // ... (demais @field decorators para cada coluna)

  @children('enderecos') enderecos!: any;
  @children('fotos') fotos!: any;
  @children('assinaturas') assinaturas!: any;

  @writer async finalizar() {
    await this.update(v => {
      v.status = 'FINALIZADA';
    });
  }

  @writer async marcarExportada() {
    await this.update(v => {
      v.status = 'EXPORTADA';
    });
  }
}
```

### `Endereco.ts`, `Foto.ts`, `Assinatura.ts`

Modelos simples seguindo o mesmo padrão, com `@relation('vistorias', 'vistoria_id')` apontando para a Vistoria pai.

## Migrações futuras

Quando o schema mudar (adicionar colunas, novas tabelas), incrementar `version` no `appSchema` e adicionar arquivo `src/data/migrations.ts` com `schemaMigrations` apropriado. WatermelonDB roda migrações automaticamente no startup.

## Observabilidade reativa (chave do auto-save)

O grande ganho do WatermelonDB é que os modelos emitem mudanças observáveis. No formulário, ao invés de gerenciar estado manualmente, conectar `react-hook-form` aos `@writer` methods e o WatermelonDB persiste e re-renderiza componentes que dependem do dado:

```typescript
// Exemplo simplificado
const vistoria = useVistoria(id);
const enderecos = useObservable(vistoria.enderecos.observe(), []);
```
