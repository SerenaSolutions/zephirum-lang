# RFC-001: Política de hash do ZEPHIRUM

## Decisão

O ZEPHIRUM Gen 1 adopta **SHA3-256 como algoritmo canónico para novos recibos,
certificados e artefactos**.

A linhagem actual em SHA-256 permanece válida como **formato legado v1**.
Nenhum recibo existente será reescrito, re-hasheado ou apresentado como se
fosse SHA3-256.

## Motivo

A divergência não é resolvida apagando uma linhagem. Ela é resolvida por
versionamento explícito:

1. `sha256-v1`: integridade dos certificados e recibos históricos.
2. `sha3-256-v2`: integridade canónica dos artefactos Gen 1.

SHA-256 e SHA3-256 respondem à mesma pergunta de integridade, mas não produzem
o mesmo digest. Um verificador que aceite ambos sem conhecer o campo de versão
pode validar bytes, mas não sabe qual contrato criptográfico está a validar.

## Contrato obrigatório

Todo novo recibo ou certificado deve declarar:

```json
{
  "hash_algorithm": "sha3-256",
  "hash_version": "v2",
  "hash_encoding": "utf-8",
  "canonicalization": "json-sort-keys-no-whitespace"
}
```

O digest é calculado sobre a representação canónica do corpo, sem o próprio
campo de digest.

Campos antigos com `CERT_HASH` ou `sha256` continuam a ser verificados apenas
pelo verificador legado, quando `hash_version` estiver ausente ou for `v1`.

## Regras de migração

1. Leitores Gen 1 devem aceitar `sha256-v1` e `sha3-256-v2`.
2. Escritores Gen 1 devem emitir apenas `sha3-256-v2`.
3. Nunca converter o digest de um recibo antigo por simples re-hash e manter o
   mesmo identificador.
4. A migração deve produzir um novo recibo, com nova identidade, referência ao
   recibo anterior e algoritmo declarado.
5. O hash prova integridade do conteúdo, não autoria, verdade matemática ou
   validade experimental.
6. Autenticidade do emissor continua sendo responsabilidade de assinatura e
   registro de confiança, não do algoritmo de hash.

## Compatibilidade

A decisão preserva os certificados históricos SHA-256 e alinha os novos
artefactos com o ecossistema Gen 1 que documenta SHA3-256. A adopção de SHA3
não declara que agentes, MCPs ou hardware estejam instalados.

## Estado

Decisão arquitectural aprovada para implementação incremental. A alteração do
writer principal e dos verificadores deve ocorrer em uma mudança separada,
acompanhada por testes de compatibilidade v1 e v2.
