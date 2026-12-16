# Radar mundial: IA e computação quântica — 2026-12-04

**Status:** pesquisa documental e proposta de arquitetura.  
**Escopo:** ZEPHIRUM/ZYQL, ISTHMUS e QuanSo OS.  
**Regra de evidência:** distinguir resultado publicado, roadmap de fornecedor, hipótese de engenharia e capacidade já implementada. Este documento não afirma vantagem quântica geral nem implementação de QML no produto.

## 1. Síntese executiva

A expressão “IA quântica” reúne duas linhas diferentes:

1. **IA para computação quântica (AI-for-Quantum):** usar aprendizado de máquina, otimização e agentes para calibrar hardware, decodificar erros quânticos, otimizar circuitos, selecionar compiladores/backends e analisar resultados.
2. **Computação quântica para IA (Quantum-for-AI / QML):** usar circuitos quânticos, kernels, modelos variacionais ou estados quânticos como parte de tarefas de aprendizado.

A primeira linha apresenta oportunidades de integração mais imediatas para a SerenaSolutions. A segunda deve entrar como laboratório experimental, com comparação rigorosa contra modelos clássicos e orçamento completo de execução.

**Recomendação:** criar uma camada de inteligência assistiva ao redor do núcleo determinístico ZYQL — nunca dentro da regra que emite o veredito. A IA pode propor circuitos, parâmetros, backends e análises; o ZEPHIRUM continua responsável por validar contratos, limites, recibos e recusas. Nenhum modelo pode transformar incerteza em aprovação.

## 2. O que a pesquisa recente indica

### 2.1 IA aplicada ao funcionamento dos computadores quânticos

- **Decodificação neural de erros:** artigo aberto em *npj Quantum Information*, publicado em 28/10/2026, descreve um decodificador baseado em Mamba com complexidade reportada O(d²), comparado a uma abordagem Transformer com O(d⁴). Os autores relatam desempenho semelhante em dados experimentais de Sycamore e vantagem em simulações de cenário de tempo real até distância de código d=9. É resultado de pesquisa específico, não prova de que qualquer decoder neural será superior em qualquer hardware.  
  Fonte: https://www.nature.com/articles/s41534-026-01403-y

- **Aprendizado por reforço para controle e correção de erros:** artigo em *Nature*, publicado em 08/07/2026, usa eventos de detecção de erros como sinal de aprendizado para um agente ajustar continuamente parâmetros de controle enquanto a computação ocorre. É uma direção promissora para calibração adaptativa, mas sua adoção exige acesso a telemetria, limites de segurança e validação por dispositivo.  
  Fonte: https://www.nature.com/articles/s41586-026-10759-2

- **Roadmap IBM:** a IBM descreve integração entre QPU e HPC, ferramentas de profiling e trabalho em decodificação de correção de erros em tempo real no seu roadmap de 2026. O próprio documento ressalta que marcos futuros são objetivos sujeitos a alteração; roadmap não deve ser tratado como resultado já entregue.  
  Fonte: https://www.ibm.com/roadmaps/quantum/2026/

### 2.2 Computação quântica aplicada ao aprendizado de máquina

As famílias mais relevantes para acompanhar são:

- **Quantum kernels / QSVM:** circuitos de feature map produzem medidas de similaridade para classificadores clássicos.
- **Variational Quantum Classifiers e QNNs:** circuitos parametrizados treinados por loop híbrido clássico-quântico.
- **QAOA e otimização híbrida:** subrotinas variacionais para problemas combinatórios; não são automaticamente algoritmos de machine learning.
- **Quantum generative models:** circuitos ou estados parametrizados usados para modelar distribuições e gerar amostras.
- **Quantum representation learning / clustering / PCA:** métodos de representação, redução e agrupamento, cuja viabilidade depende do modelo de acesso aos dados.
- **Quantum-inspired ML:** algoritmos clássicos inspirados em ideias quânticas. Devem ser rotulados como clássicos, não como execução em QPU.

Uma revisão sistemática de 2026 catalogou 142 artigos revisados por pares publicados entre 2016 e 2025 e enfatizou comparação com baselines clássicos e contabilização de recursos. Outra pesquisa experimental de 2026 analisou 107 estudos divulgados entre 2024 e 06/08/2026. Em conjunto, essas revisões reforçam que resultados dependem de encoding, número de qubits, profundidade, shots, ruído, pré-processamento e qualidade do baseline.  
Fontes:
- https://www.sciencedirect.com/science/article/abs/pii/S0957417426010407
- https://www.mdpi.com/2624-960X/8/4/123
- https://link.springer.com/article/10.1007/s10462-026-11744-x

### 2.3 Limitações que precisam constar no projeto

- **Barren plateaus:** gradientes podem desaparecer em circuitos variacionais, dificultando treinamento.
- **Data loading:** codificar grandes conjuntos clássicos em estados quânticos pode consumir recursos que anulam ganhos.
- **Ruído e decoerência:** medições e parâmetros variam com dispositivo, calibração e tempo.
- **Shots e latência:** custo real inclui fila, execução, repetição, mitigação e processamento clássico.
- **Comparação injusta:** comparar QML com baseline clássico fraco ou excluir pré-processamento pode produzir falsa impressão de vantagem.
- **Escalabilidade:** bons resultados em datasets pequenos, simuladores ou circuitos rasos não demonstram vantagem prática geral.

Revisão crítica recente conclui que kernels quânticos e pipelines variacionais podem ser competitivos em benchmarks selecionados, mas a evidência robusta de vantagem prática ponta a ponta continua limitada e sensível a orçamento e metodologia.  
Fonte: https://assets-eu.researchsquare.com/files/rs-9311359/v1_covered_f37eb343-e0a8-4081-8d4d-fa3b611ab59d.pdf

## 3. Arquitetura proposta para a SerenaSolutions

### Camada A — ZEPHIRUM/ZYQL: núcleo de decisão verificável

Responsabilidades:
- preservar lógica trivalente e recusa explícita;
- validar entradas, orçamento, tolerâncias e contratos;
- exigir recibos e evidências para decisões;
- registrar proveniência do modelo, versão, parâmetros e dados usados;
- impedir que uma recomendação probabilística de IA seja tratada como prova.

**Invariante:** IA sugere; ZYQL valida e decide. Modelo generativo não pode escrever diretamente um veredito certificado.

### Camada B — Quantum Intelligence Advisor (novo módulo proposto)

Componente inicialmente consultivo, sem autoridade para executar QPU sozinho:

1. **Circuit Advisor:** sugere decomposição, profundidade, conectividade e alternativas de circuito.
2. **Backend Selector:** estima adequação de CPU, GPU, simulador ou QPU usando dados medidos e restrições declaradas.
3. **Noise & Calibration Analyst:** resume calibração, ruído e deriva a partir de dados disponíveis.
4. **QEC Research Adapter:** interface experimental para decodificadores clássicos/neuronais; não reivindica correção de erros em hardware sem integração e ensaio real.
5. **QML Lab:** experimentos reprodutíveis com kernels, VQC/QNN e modelos generativos, isolados do caminho de produção.
6. **Evidence Reporter:** gera relatórios comparativos com métricas, custo e limites.

Cada saída deve ser tipada como `SUGGESTION`, `MEASURED`, `SIMULATED`, `REFUSED` ou `UNVERIFIED`; sugestão de modelo nunca é evidência experimental.

### Camada C — ISTHMUS: contratos e interoperabilidade

Adicionar futuramente contratos explícitos para:
- metadados do modelo (nome, versão, hash, licença e origem);
- backend e classe de determinismo;
- entrada/saída, shots, orçamento, timeout e tolerâncias;
- separação entre dado medido, simulado e inferido;
- motivo de recusa e trilha de proveniência;
- serialização canônica e verificação de recibos.

A camada ISTHMUS deve continuar independente do fornecedor e não deve exigir dependência de framework de ML no núcleo.

### Camada D — QuanSo OS: plano de execução híbrida

O QuanSo pode hospedar o painel e o orquestrador de experimentos:
- fila de jobs clássicos, simulados e QPU;
- recomendação explicável de backend;
- execução somente após validação do orçamento e das políticas;
- telemetria de ruído, latência, shots e custo;
- comparação de resultados e recibos;
- modo seguro: se telemetria estiver ausente ou dispositivo não confiável, recusar ou encaminhar para simulação claramente identificada.

A IA não deve alterar calibração nem disparar jobs físicos de forma autônoma na primeira versão.

## 4. Plano de integração incremental

| Etapa | Entrega | Critério de aceite |
|---|---|---|
| 0 — Radar | Este inventário com fontes e maturidade | Cada afirmação aponta para fonte e estado |
| 1 — Contrato | Esquema de Quantum Intelligence Advisor | Campos medido/simulado/sugerido obrigatórios |
| 2 — Baselines | Benchmark clássico vs QML | Mesmo dataset, split, tuning e orçamento |
| 3 — QML Lab | Kernel quântico e VQC experimental | Reproduzível em simulador; QPU opcional e identificado |
| 4 — AI-for-Quantum | Analisador de circuitos/ruído e seletor consultivo | Recomendações avaliadas contra heurísticas fixas |
| 5 — QEC research | Adaptador de decoder clássico/neural | Dataset e métricas publicados; sem alegação de QEC em QPU sem teste |
| 6 — Integração QuanSo | Painel de jobs e evidências | Nenhum job sem orçamento, consentimento e recibo |

## 5. Protocolo mínimo de avaliação

Todo experimento de IA quântica deve registrar:

- hipótese e métrica pré-registradas;
- dataset, versão, licença, divisão treino/validação/teste e seed;
- baseline clássico forte e tuning equivalente;
- algoritmo, embedding/encoding, ansatz e otimizador;
- qubits, profundidade, portas, shots, backend, transpiler e versões;
- tempo de fila, tempo de QPU, tempo clássico e custo estimado/real;
- ruído, calibração, mitigação e incerteza estatística;
- resultado bruto, recibo selado e instruções para reprodução.

**Regra de vantagem:** só declarar vantagem quando houver comparação ponta a ponta, baseline forte, orçamento equivalente, repetição independente e evidência de escalabilidade relevante. Caso contrário, usar “resultado experimental”, “paridade” ou “não demonstrado”.

## 6. Primeiros experimentos recomendados

1. **QML-01 — Quantum kernel vs SVM clássico:** dataset pequeno, split fixo, múltiplas seeds, custo de encoding e shots incluídos.
2. **QML-02 — VQC vs MLP/Logistic Regression:** circuito raso, análise de trainabilidade e comparação de tempo total.
3. **AIQ-01 — Recomendador de backend:** comparar regras determinísticas com modelo de ranking; medir taxa de recomendações inviáveis e custo previsto vs real.
4. **AIQ-02 — Circuit advisor:** comparar sugestões de otimização com compilação padrão, medindo profundidade, portas de dois qubits, fidelidade estimada e resultado.
5. **QEC-01 — Decoder neural em dados públicos/simulados:** começar em replay offline, comparar com decoder de referência e medir acurácia, latência e robustez. Não conectar a controle de hardware.

## 7. Decisões de engenharia

- Manter o núcleo ZYQL sem dependência obrigatória de PyTorch, JAX ou frameworks QML.
- Colocar integrações de IA em extras opcionais e adaptadores.
- Fixar versões e registrar hashes de modelos/datasets.
- Nunca usar LLM para gerar recibo de evidência ou inventar resultado.
- Não executar em hardware real sem credencial, orçamento, aprovação e backend explicitamente identificado.
- Separar pesquisa, protótipo, simulação, teste real e produção em todos os documentos.
- Não modificar a branch principal sem revisão.

## 8. Fontes primárias e revisões para acompanhamento

1. Lee, Hur & Park (2026), *Scalable neural decoders for practical real-time quantum error correction*, npj Quantum Information: https://www.nature.com/articles/s41534-026-01403-y
2. *Reinforcement learning control of quantum error correction*, Nature (08/07/2026): https://www.nature.com/articles/s41586-026-10759-2
3. IBM Quantum roadmap (atualização de março de 2026): https://www.ibm.com/roadmaps/quantum/2026/
4. Abu Zitar et al. (2026), revisão sistemática de QML: https://link.springer.com/article/10.1007/s10462-026-11744-x
5. Rivas et al. (2026), *Quantum Machine Learning: An Experimental Survey*: https://www.mdpi.com/2624-960X/8/4/123
6. Revisão de 142 artigos e avaliação de uso prático: https://www.sciencedirect.com/science/article/abs/pii/S0957417426010407
7. Revisão crítica sobre alegações de vantagem em QML: https://assets-eu.researchsquare.com/files/rs-9311359/v1_covered_f37eb343-e0a8-4081-8d4d-fa3b611ab59d.pdf

---

**Conclusão:** o caminho mais sólido para a SerenaSolutions é começar com IA que melhora engenharia, seleção, observabilidade e verificação da computação quântica. Em paralelo, manter QML como laboratório experimental mensurável. Isso aproveita a arquitetura Proof → Compute e a disciplina de recibos do ZEPHIRUM sem prometer uma vantagem quântica que a evidência atual ainda não sustenta de forma geral.
