# DOSSIÊ TÉCNICO — FRAUNHOFER QUBIT (arXiv:2603.06830v1)

**Autor do dossiê:** QUANTUM RESEARCH, SerenaSolutions
**Data de análise:** 2026-12-01
**Estado:** concluído — fonte primária lida integralmente (8/8 páginas)

---

## 0. Proveniência e convenções de leitura

| Item | Valor |
|---|---|
| Fonte primária (texto) | `quantum/ma2026_fraunhofer.txt` |
| Tamanho | 34.462 bytes / **33.894 caracteres** UTF-8 (coincide com o valor declarado na tarefa) |
| SHA-256 (txt) | `863d6522cedc154c88e233d0fb3a3a93c3494afacfb1f7f70a3d7aaf963577c9` |
| Fonte primária (PDF) | `quantum/ma2026_fraunhofer.pdf` |
| SHA-256 (pdf) | `1bbbb5496f4c74c8bdc8a26a48f46da9d559b7e71057d16c09a794fc0ca0db23` |
| Páginas do PDF | **8** (confirmado por extracção página-a-página) |
| Figuras | 5 (Figs. 1–5) |
| Referências | 31 ([1]–[31]) |

**Método desta análise.** O `.txt` foi lido integralmente. Para atribuir páginas, o PDF foi
re-extraído **página a página** e cada citação foi localizada na página onde ocorre — as
páginas indicadas abaixo são as do PDF, não estimativas. Nada foi parafraseado dentro de aspas.

**Normalização aplicada às citações** (declarada para que qualquer revisor possa reverter e comparar):

1. **Hifenização de fim de linha removida:** `signif-` + `icantly` → `significantly`.
2. **Notação matemática restituída.** A extracção de PDF achata subscritos e expoentes em texto
   plano. Nas citações repõe-se a notação do PDF: `Φ 0` → `Φ₀`, `E C` → `E_C`, `α pert` → `α_pert`,
   `αtri∝( eEJ/EC)2/3` → `α_tri ∝ (Ẽ_J/E_C)^(2/3)`, `T p` → `T_p`, `n g` → `n_g`.
3. **Artefacto do til em Ẽ_J.** O extractor lê o til de `Ẽ_J` de forma **inconsistente**: 11 vezes
   como `f` (`fEJ`) e 4 vezes como `e` (`eEJ`). Ambas as grafias no `.txt` são a mesma grandeza,
   `Ẽ_J`, e é assim que aparecem neste dossiê.
4. **Espaços em fórmulas inline.** O extractor perde espaços junto a itálicos (`quantumh/2e`,
   `atϕ=πand`). As citações repõem o espaçamento legível; a comparação com o `.txt` é feita
   ignorando espaços.

**Verificação `[VERIF]`:** as citações do artigo neste documento foram comparadas
programaticamente com o `.txt` (comparação insensível a espaços, após a normalização acima):
**todas as 16 citações do artigo conferem**; o 17.º bloco de citação é texto próprio desta
declaração (§6.0), não do artigo.

**Legenda de marcação usada em todo o documento:**

- `[TEXTO]` — afirmação contida no artigo (com citação e página).
- `[VERIF]` — verificação própria (aritmética, auditoria de termos, Monte Carlo). **Não** é alegação do artigo.
- `[PLATAFORMA]` — facto sobre o IBM Quantum, obtido de documentação IBM, não do artigo.
- `[INCERTO]` — ponto em que o texto é ambíguo ou não permite decidir.

**Mapa de páginas do PDF (para navegação):**

| Página | Conteúdo |
|---|---|
| 1 | Título, autores, afiliações, data, abstract, Introduction, Fig. 1, início da secção *Model* |
| 2 | Fig. 2, Eqs. (1)–(3), secção *Anharmonicity*, Eq. (4), legenda da Fig. 3 |
| 3 | Eq. (5), *Reflectionless channels*, Eqs. (6)–(9), Eq. (10), início de *Inhomogeneous electrostatic potential* |
| 4 | Fig. 4, resultados tight-binding, *Disorder*, *Conclusions*, *Acknowledgments*, refs. [1]–[5] |
| 5 | refs. [5]–[31] |
| 6 | Apêndice A (*Semiclassical calculation of the Josephson potential*) |
| 7 | Apêndice A (interfaces imperfeitas), Apêndice B (*Phase and charge basis*), início do Apêndice C |
| 8 | Apêndice C (*Tight binding model simulation*), Eqs. (C4)–(C7), parâmetros numéricos |

---

## 1. Registo bibliográfico

| Campo | Valor `[TEXTO]` |
|---|---|
| **Título** | *Anharmonicity and Charge-Noise Sensitivity of Fraunhofer Qubit* |
| **Identificador** | `arXiv:2603.06830v1 [cond-mat.mes-hall]` |
| **Data no carimbo arXiv** | 6 de Março de 2026 (p. 1, rodapé) |
| **Data no cabeçalho do manuscrito** | `(Dated: March 10, 2026)` (p. 1) |
| **Autores** | Longyu Ma¹, Tony Liu¹, Javad Shabani², Kasra Sardashti³˒⁴, Vladimir E. Manucharyan⁵, Maxim G. Vavilov¹ |
| **Afiliação 1** | Department of Physics, University of Wisconsin–Madison, Madison, Wisconsin 53562, USA (Ma, Liu, Vavilov) |
| **Afiliação 2** | Center for Quantum Information Physics, Department of Physics, New York University, New York 10003, USA (Shabani) |
| **Afiliação 3** | Department of Physics, University of Maryland, College Park, Maryland 20740, USA (Sardashti) |
| **Afiliação 4** | Laboratory for Physical Sciences, University of Maryland, College Park, Maryland 20740, USA (Sardashti) |
| **Afiliação 5** | Institute of Physics, Ecole Polytechnique Federale de Lausanne, CH 1015 (Manucharyan) |
| **Financiamento** | `This work has received funding from the ARO NextNEQST program (contract no. W911-NF22-10048).` (p. 4) |
| **Software** | `Some parts of our numerical simulations were performed using the kwant [27] and QuTiP [28, 29] python packages.` (p. 4) |
| **Agradecimentos** | Arunav Bordoloi, Shukai Liu, Charles Marcus (p. 4) |
| **Extensão** | 8 páginas, 5 figuras, 31 referências |

### 1.1 Tipo: **TEÓRICO** (não experimental)

A classificação não é inferida por ausência de indícios vagos — é declarada pelo próprio texto e
confirmada por auditoria de vocabulário:

1. **Declaração explícita no abstract (p. 1):**
   > "We present a **theory** of a flux-tunable superconducting qubit, the ”Fraunhofer qubit,” based
   > on the Fraunhofer interference in a wide ballistic Josephson junction."

2. **Nenhum termo experimental em todo o documento** `[VERIF]`. Auditoria de texto completo
   (8 páginas, pesquisa case-insensitive):

   | Termo pesquisado | Ocorrências |
   |---|---|
   | `experiment` | **0** |
   | `measur` (measure/measurement/measured) | **0** |
   | `fabricat` (fabricated/fabrication) | **0** |
   | `sample` | **0** |
   | `data` | **0** |
   | `T1` | **0** |
   | `T2` | **0** |
   | `dephas` (dephasing) | **0** |

3. **Natureza das 5 figuras:** Fig. 1 é `Schematic of the Fraunhofer qubit` (p. 1); Figs. 2 e 3 são
   curvas de diagonalização numérica do Hamiltoniano; Fig. 4 é `Tight-binding simulation` (Kwant);
   Fig. 5 é `An example of a quasi-classical electron/hole trajectory` (p. 6) — uma ilustração
   esquemática. **Nenhuma figura é micrografia, foto de amostra ou varrimento de medida.**

4. **O verbo "observe" é numérico, não laboratorial.** Todas as ocorrências apontam para figuras
   calculadas: `We observe a significant enhancement of the anharmonicity at the moderate flux
   values Φ ≲ Φ₀, see Fig. 3` (p. 2). Igualmente, `We demonstrated that the magnetic field provides
   a controllable trade-off...` (p. 4) refere-se ao enquadramento analítico, imediatamente seguido
   de `This analytical framework, rooted in the short-junction formula for Andreev bound states`.

5. **Métodos declarados:** fórmula de Beenakker/Andreev para a junção curta (Apêndice A),
   diagonalização do Hamiltoniano em base de fase (Apêndice B), modelo tight-binding Kwant
   (Apêndice C). Nenhum destes é um método de medida.

**Conclusão do registo:** é um artigo de **teoria + simulação numérica**. A palavra `device`
aparece apenas em sentido genérico (transmon/SQUID na introdução; e na conclusão: "a device in
which a uniform perpendicular magnetic field serves as a tool..."), nunca como dispositivo
existente.

`[INCERTO]` — há uma discrepância de 4 dias entre o carimbo arXiv (6 Mar 2026) e a data do
manuscrito (10 Mar 2026). É normal em versões submetidas e não afecta nenhuma alegação, mas fica
registado. O identificador `2603.xxxxx` é consistente com Março de 2026.

---

## 2. Alegações centrais (com citação e localização)

Todas as 10 alegações abaixo têm apoio textual directo. A coluna "suporte" indica se a alegação é
analítica, numérica ou ambas, conforme o próprio texto declara.

### C1 — O potencial de Josephson é uma média sobre uma janela de fase proporcional a Φ

> "In this regime, a uniform perpendicular magnetic field effectively averages the zero-field
> potential over a phase window 2πΦ/Φ₀ (See Appendix A)"
> — **p. 2, secção *Model*, imediatamente antes da Eq. (2)**

Abstract (p. 1): `As magnetic flux threads the junction, the Josephson potential is effectively
averaged over a phase window proportional to Φ.`

*Suporte:* analítico (Apêndice A) + estrutura da Eq. (2). Ver §3.1.

### C2 — Para junções perfeitamente transparentes (T = 1), o poço torna-se triangular perto de Φ₀, com forte aumento de |α|

> "For perfectly transmitting junctions, as flux approaches one flux quantum h/2e, the flux
> averaging transforms the potential near its minimum from a quadratic to a triangular shape,
> resulting in significantly enhanced anharmonicity."
> — **p. 1, abstract**

E, na secção *Reflectionless channels* (p. 3):

> "As ϕ continues to increase, the right side of the phase averaging window crosses the cusp located
> at ϕ = π and the potential V(ϕ,Φ) transitions to a triangular shape (see Fig. 1b)."

*Suporte:* numérico (Eq. 1 diagonalizada) + aproximação de poço triangular (Eqs. 6–9).

### C3 — O aumento de |α| sobrevive a canais com transparência inferior a 1

> "This enhancement persists for junctions with lower transparency conducting channels."
> — **p. 1, abstract**

Quantificado pela teoria de perturbação, Eq. (5) (p. 3):

> "From Eq. (5), we observe that for T < 1, the magnitude of the anharmonicity increases with Φ, see
> the inset in Fig. 3. The result obtained from numerical solution of the Hamiltonian, Eq. (1), is in
> good agreement with the perturbative result, Eq. (5), for typical values of T < 1 and Φ/Φ₀ ≲ 1."

*Suporte:* analítico (Eq. 5) + numérico, declarados concordantes.

### C4 — No limite de fluxo baixo, a anharmonicidade de uma junção sem reflexão é independente do fluxo e vale −E_C/4

> "Equation (5) gives flux-independent α_pert = −E_C/4."
> — **p. 3, *Reflectionless channels***

Legenda da Fig. 3 (p. 2): `In the low-flux regime, the anharmonicity of a reflectionless junction is
flux-independent and remains at E_C/4` (a legenda escreve E_C/4 por se tratar do módulo; a Eq. (5)
dá o valor com sinal, −E_C/4).

*Suporte:* analítico. `[VERIF]` verifica-se directamente na Eq. (5): com T = 1 o termo
3(1−T)/(...)² anula-se. Ver Anexo A.

### C5 — Para T = 1, a teoria de perturbação falha a partir de Φ/Φ₀ ≈ 0.75, onde os numéricos começam a subir

> "While this is consistent with the numerics at small values of Φ (see Fig. 3), the numerical
> results indicate that α begins to increase at Φ/Φ₀ ≈ 0.75. This discrepancy develops when a weakly
> anharmonic approximation, Eq. (5), breaks down as Φ → Φ₀."
> — **p. 3, *Reflectionless channels***

*Suporte:* comparação explícita numérico vs. perturbação. **Este é o ponto mais frágil da teoria
analítica e o artigo di-lo de forma aberta** — não é uma falha escondida.

### C6 — No regime triangular, α escala como (Ẽ_J/E_C)^(2/3) com coeficiente η ≈ −0.6496

> "Note that α_tri is much larger than the flat anharmonicity in the low field regime. Comparing
> α_tri with the numeric results, we see that there is good agreement when Φ is close to Φ₀ but
> still not the Cooper pair box."
> — **p. 3, após a Eq. (9)**

E (p. 3):

> "In contrast to the conventional transmon, the anharmonicity of the Fraunhofer qubit is enhanced by
> the additional scaling factor α_tri ∝ (Ẽ_J/E_C)^(2/3), when increasing Ẽ_J increases the
> anharmonicity."  — **p. 3, após a Eq. (9)** (expoente restituído da notação achatada `)2/3`)

*Suporte:* analítico (Eqs. 8–9, poço linear → equação de Airy) + comparação numérica.

### C7 — A protecção contra ruído de carga mantém-se exponencial enquanto Ẽ_J(Φ) ≫ E_C

> "The Fraunhofer qubit energy spectrum remains exponentially insensitive to the charge noise
> provided that Ẽ_J(Φ) ≫ E_C."
> — **p. 3, após a Eq. (10)**

E, na introdução (p. 1):

> "At the same time, the sensitivity to charge noise remains exponentially suppressed, preserving
> the key operational advantage of the transmon architecture."

*Suporte:* analítico — a Eq. (10) é a forma transmon conhecida da dispersão de carga, com Ẽ_J
substituído pelo valor dependente do fluxo. **Não há cálculo de ruído de fluxo** (ver §7).

### C8 — Simulações tight-binding com potencial electrostático não uniforme confirmam o aumento de |α|

> "Microscopic tight-binding simulations that include inhomogeneous electrostatic potential and
> disorder confirm the enhancement of anharmonicity."
> — **p. 1, abstract**

E (p. 4):

> "the tight-binding simulations consistently confirm the predicted enhancement of anharmonicity,
> showing strong agreement with our analytical results."

Método (p. 3): `To validate our analytical framework, we perform microscopic simulations using a
tight-binding model (see Appendix C and Ref. [27]). By incorporating a potential well in the normal
region, we generate a distribution of transmission coefficients {T_p}.`

*Suporte:* numérico (Kwant), incluindo o ponto sutil declarado em p. 3–4: canais muito transparentes
seguem o limite triangular, canais pouco transparentes seguem a Eq. (5), e `the overall system
response is a composite that cannot be fully captured by either limit alone`
(frase contínua no PDF; no `.txt` está interrompida pela legenda da Fig. 4, que cai entre
"composite" e "that" — por isso não é detectável por pesquisa de cadeia única).

### C9 — A desordem produz "impressões digitais magnéticas" acima de Φ₀ e sweet spots adicionais

> "the critical current exhibits irregular variations that are unique to each specific disorder
> realization, acting as ”magnetic fingerprints.”"
> — **p. 4, *Disorder***

> "This observation suggests that disordered junctions can confer a strategic advantage by creating
> additional flux sweet spots without sacrificing the system’s necessary charge protection."
> — **p. 4, fim de *Disorder***

*Suporte:* numérico (várias realizações de desordem, Fig. 4c–d). `[INCERTO]` — o número de
realizações não é indicado (a legenda diz apenas `for several disorder realizations`), e há **um
único** nível de desordem (U = 3µ ⇒ l₀ ≈ 13 nm).

### C10 — Existe um ponto de operação que equilibra anharmonicidade e protecção contra ruído de carga

> "These results establish a framework for flux control in hybrid superconducting circuits,
> providing an operating point where anharmonicity and charge-noise protection can be optimally
> balanced."
> — **p. 1, abstract**

*Suporte:* **qualitativo.** `[VERIF]` A palavra `optim` ocorre apenas duas vezes em todo o artigo:
neste abstract e em "optimized gatemon architectures" (conclusão, p. 4). **Não há função de mérito,
nem optimização, nem ponto óptimo numérico identificado no corpo do texto.** Esta é a alegação mais
fraca do artigo e deve ser lida como enquadramento, não como resultado.

---

## 3. Método

### 3.1 Interferência de Fraunhofer e janela de fase

O artigo trata uma junção SNS balística **larga e curta**: `width is much larger than the length`
(p. 2) e, no Apêndice A, o limite de junção curta é definido por o comprimento da junção ser muito
menor que o comprimento de coerência supercondutor ℏv_F/Δ (notação nossa: L ≪ ℏv_F/Δ). Um campo perpendicular uniforme faz com que cada trajectória
electrão/buraco adquira uma fase magnética dependente da coordenada transversal y. O Apêndice A
obtém, para interfaces perfeitas, a Eq. (A5):

    Φ_m(y) = ∫_{-L/2}^{L/2} B(y + x tanθ_p) dx = B L y

e depois a Eq. (A7), que é a média de cos(ϕ/2 + BLy) sobre a largura W. Como a variável
θ = ϕ/2 + BLy varre uma janela de largura BLW = (2π/Φ₀)·Φ (com Φ = BLW o fluxo através da área da
junção), obtém-se a Eq. (2):

    V(ϕ,Φ) = Σ_{p=1}^{N} (Φ₀/2πΦ) ∫_{ϕ−πΦ/Φ₀}^{ϕ+πΦ/Φ₀} dθ E_p(θ)          (2)

`[VERIF]` O prefactor Φ₀/(2πΦ) é exactamente o inverso da largura da janela (2πΦ/Φ₀): a Eq. (2) é,
literalmente, **uma média** de E_p sobre a janela — não uma soma com peso 1/N. Por isso V escala com
o número de canais N, o que é consistente com Ẽ_J(0) ≈ NΔ/2 (Anexo A). Esta é uma verificação de
estrutura, não uma alegação do artigo.

A janela cresce linearmente com Φ e o seu centro é ϕ. É esta janela que, ao atingir o "cusp" em
ϕ = π (o ponto não-analítico de E_p), converte o poço quadrático em poço triangular — o mecanismo
central do artigo.

Para canais imperfeitos (Apêndice A), o mesmo resultado é reobtido via equação espectral com
matrizes de scattering e matrizes de propagação U±(y) = diag(e^{±iΦ(y)}, e^{∓iΦ(y)}), mostrando que
a fase magnética entra como deslocamento da fase de Josephson: ε_p(y,ϕ) = ε_p⁽⁰⁾(ϕ + 2Φ_m(y))
(Eq. A13).

### 3.2 Energia de Andreev e Hamiltoniano

- Energia de ligação por canal (Eq. 3, p. 2, seguindo Akhmerov/Beenakker [20, 24, 25]):
  `E_p(ϕ) = Δ √(1 − T_p sin²(ϕ/2))`, com `T_p ∈ [0,1]`.
- Hamiltoniano (Eq. 1, p. 2): `Ĥ = 4E_C(n̂ − n_g)² + V(ϕ̂, Φ)`, com `[ϕ̂, n̂] = i`.
- Anharmonicidade (Eq. 4, p. 2): `α = E₂ − 2E₁ + E₀`.

### 3.3 Diagonalização em base de fase

Apêndice B (p. 7): ϕ é discretizado numa grelha uniforme; o offset charge entra por **condição de
fronteira tipo Bloch** `ψ(ϕ+2π) = e^{i2πn_g} ψ(ϕ)` (Eq. B1). O texto justifica esta escolha: é
eficiente precisamente para potenciais obtidos numericamente (com desordem), onde a base de carga
exigiria muitas harmónicas de Fourier. Alternativamente, com potencial analítico, apresenta a
expansão em harmónicas com envelope `sinc(nπΦ/Φ₀)` (Eq. B2) e o Hamiltoniano em base de carga
truncada (Eq. B3).

Parâmetros declarados (p. 2): `E_C/h = 200 MHz`, `Δ/h = 50.7 GHz`, `N = 20 channels`.

### 3.4 Teoria de perturbação (Eq. 5) e poço triangular (Eqs. 6–9)

Expansão de V a quarta ordem em ϕ para um coeficiente único T (Eq. 5, p. 3):

    α_pert(Φ) = −(E_C/4) · [ 1 + 3(1−T) / (1 − T sin²(πΦ/2Φ₀))² ]

Poço triangular (Eqs. 6–7, p. 3), com "largura de detuning" `ϕ_T = π(1 − Φ/Φ₀)`:

    V(ϕ,Φ) − V(0,Φ) ≈ Ẽ_J(Φ) · { (1/2)ϕ²/ϕ_T , |ϕ| < ϕ_T ;  |ϕ| − ϕ_T/2 , |ϕ| > ϕ_T }

Níveis de Airy (Eq. 8) e anharmonicidade (Eq. 9):

    E_n(Φ) = 4^{1/3} x_n E_C (Ẽ_J/E_C)^{2/3},  x₀ ≈ 1.0188, x₁ ≈ 2.3381, x₂ ≈ 3.2482
    α_tri(Φ) = η E_C (Ẽ_J/E_C)^{2/3},  η = 4^{1/3}(x₂ − 2x₁ + x₀) ≈ −0.6496

`[VERIF]` O η declarado reproduz-se exactamente a partir dos zeros de Airy indicados: ver Anexo A.

Dispersão de carga (Eq. 10, p. 3): forma transmon habitual em Ẽ_J, com
`ε_m ∝ (Ẽ_J/2E_C)^{m/2+3/4} exp(−√(8Ẽ_J/E_C))`.

### 3.5 Tight-binding com potencial electrostático não uniforme e desordem

Apêndice C (pp. 7–8), pacote **Kwant** [27]:

- Rede quadrada, `a = 10 nm`, `W = 300a` (= 3 µm), `L = 10a` (= 100 nm) — razão W/L = 30, coerente
  com o regime de junção larga.
- `t/h = 2.3 THz`, `µ/h = 5.79 THz`, `λ_F ≈ 40 nm`.
- Gauge `A = (−By, 0, 0)`; hoppings com fase de Peierls; onsite `4t − µ + V(x,y)` (Eq. C1).
- **Potencial não uniforme:** `V(x,y) = ΔV` na região normal para interfaces imperfeitas; a
  distribuição {T_p} é extraída do espectro de `t̂t̂†` **no limite de fluxo zero** e depois injectada
  na Eq. (2) analítica para comparação (é assim que as curvas tracejadas da Fig. 4b são produzidas).
- **Desordem:** `V(x,y)` uniformemente distribuído em `[−U/2, U/2]`, com `l₀ = 6λ_F³µ²/(π³a²U²)`
  (Eq. C7). Com `U = 3µ` obtém-se `l₀ ≈ 13 nm`, **mais curto** que `L = 100 nm`.
- Corrente: `I(ϕ) = (2e/ħ) Σ_p dE_p/dϕ` (Eq. C6), `I_c = max_ϕ I(ϕ)` vs. fluxo → padrão de
  Fraunhofer (Fig. 4c).

Note-se o que isto significa: a "confirmação" do tight-binding é feita em **dois níveis** — (i) o
modelo microscópico gera o potencial macroscópico V(ϕ,Φ) e a distribuição de transparências; (ii)
esse potencial é diagonalizado como Hamiltoniano de qubit. A concordância entre as duas vias é o
argumento de validade do artigo.

`[INCERTO]` — Apêndice A afirma (p. 6): `We consider the low-field regime, in which the cyclotron
radius is small compared with the junction size and the classical trajectories are straight lines
between the superconducting electrodes`. Baixo campo implica raio de ciclotrão **grande**, e
trajectórias rectas exigem encurvamento desprezável — ou seja, a frase parece invertida (ou
"small" refere-se a outra grandeza, p.ex. o comprimento magnético). O texto não resolve a
ambiguidade. Não invalida o resultado (a Eq. A5 só usa a fase de Peierls, não a curvatura), mas é
uma inconsistência textual a registar.

---

## 4. O que o artigo NÃO alega

Esta secção é uma auditoria negativa explícita, feita por pesquisa de texto completo no PDF
(`[VERIF]`, 8 páginas). É o resultado mais importante do dossiê para efeitos de decisão.

### 4.1 Não existe dispositivo fabricado

- `fabricat*`: **0 ocorrências**.
- Nenhuma referência a wafer, stack de materiais própria, litografia, evaporadores, sala limpa,
  criostato, cablagem, calibração.
- Os materiais InAs/Al aparecem **apenas como motivação e citação** ([15] Elfeky et al. PRX Quantum
  4, 030339 (2023); [16] Strickland et al. PRR 6, 023094 (2024); [23] Liu et al. Nat. Commun. 17,
  740 (2025)), nunca como dispositivo deste artigo.
- Fig. 1 é explicitamente `Schematic of the Fraunhofer qubit`. As Figs. 2–4 são cálculos. A Fig. 5 é
  um desenho de trajectória semiclássica.

**Não há dispositivo. O "Fraunhofer qubit" é, neste artigo, uma construção teórica.**

### 4.2 Não há medições de T1 nem de T2

- `T1`: **0 ocorrências**. `T2`: **0 ocorrências**. `dephas*`: **0 ocorrências**.
- `measur*`: **0 ocorrências**. `data`: **0 ocorrências**.
- A cadeia `coherence` (que também apanha `decoherence`) aparece 4 vezes: (i) `increased decoherence [15,16]` dos gatemons (p. 1,
  motivação); (ii) `diminish the qubit's coherence and anharmonicity` (p. 1, motivação);
  (iii) `superconducting coherence length ℏv_F/Δ` (p. 2, definição do limite de junção curta);
  (iv) título da referência [4] (p. 4). **Nenhuma é uma grandeza medida.**

### 4.3 Não há dados experimentais de qualquer tipo

Não há histogramas de contagem, traços de oscilação temporal, tabelas de parâmetros medidos,
números de amostra, nem barras de erro experimentais. As únicas "barras de erro" implícitas são a
variação entre realizações de desordem (Fig. 4c–d), que é uma variação **numérica**.

### 4.4 O que o artigo alega, mas apenas como programa

- `Future investigations incorporating material defects and spin–orbit coupling will further refine
  the modeling of these devices` (p. 4) — trabalho futuro, não resultado.
- `paving the way for optimized gatemon architectures` (p. 4) — enquadramento.
- "optimally balanced" (§C10) — sem optimização realizada.

### 4.5 Consequência para a SerenaSolutions

Qualquer afirmação do tipo "o Fraunhofer qubit foi demonstrado", "tem T1 = X", "supera o transmon"
**não tem base neste artigo**. O artigo fornece uma previsão teórica verificável por cálculo, não uma
demonstração. Isto deve ser dito assim, sem mitigação.

---

## 5. IBM Quantum (plano gratuito): o que é testável e o que não é

### 5.1 Enquadramento `[PLATAFORMA]`

- O plano **Open** do IBM Quantum dá acesso gratuito até **10 minutos (600 s) de runtime por 28
  dias**; em 2026 foi anunciada uma extensão promocional de +180 min ao longo de 12 meses para
  utilizadores activos (a verificar no momento da execução). Fonte: documentação IBM "Plans
  overview" e blog "Doubling down on open-access quantum computing".
- O **controlo ao nível de pulso foi removido** de todas as QPUs de produção IBM em **3 de Fevereiro
  de 2025**, e `qiskit.pulse` foi removido no Qiskit 2.0. Fonte: guias IBM "Migrate from Qiskit Pulse
  to fractional gates" e "Qiskit v2.0 migration guide".
- Consequência dura: no plano gratuito só existem **circuitos ao nível de portas + medida**. Não há
  espectroscopia, não há calibração de amplitude de π-pulso, não há `ShiftPhase`/`Play`.

### 5.2 Tabela de separação

| Elemento do artigo | Testável no plano free? | Razão |
|---|---|---|
| Desenho da junção (SNS balística, W ≫ L, InAs/Al) | **NÃO** | Transmons IBM usam junções túnel Al/AlOx fixas; o utilizador não desenha junções, geometrias nem escolhe materiais. |
| Média de Fraunhofer / janela de fase ∝ Φ (Eq. 2) | **NÃO** | Requer campo magnético perpendicular aplicado e controlado pelo utilizador; os dispositivos de frequência fixa do plano free não expõem esse knob. |
| Anharmonicidade α(Φ) e o seu aumento (Eqs. 4–5, Fig. 3) | **NÃO** | Medir α exige espectroscopia de dois tons / pulsos de frequência variável → controlo de pulso, removido em 2025. |
| Poço triangular e α_tri ∝ (Ẽ_J/E_C)^{2/3} (Eqs. 6–9) | **NÃO** | Dupla barreira: exige o dispositivo certo **e** espectroscopia. |
| Dispersão de carga ε_m e sensibilidade a n_g (Eq. 10) | **NÃO** | Não existe knob de offset charge; n_g não é ajustável pelo utilizador. |
| Padrão de Fraunhofer em I_c(Φ) (Fig. 4c) | **NÃO** | Requer transporte DC / medida de corrente numa junção — não é uma QPU. |
| "Magnetic fingerprints" e sweet spots com desordem (Fig. 4d) | **NÃO** | Requer fluxo + várias amostras desordenadas. |
| **Erro de leitura** e₀, e₁ (prep 0 / prep 1) | **SIM** | Circuitos triviais + medida. É caracterização do dispositivo IBM, não do artigo. |
| **T1** por X + delay + medida | **SIM** | `delay` é instrução de circuito (sem pulso). É caracterização do dispositivo IBM. |
| **T2\*** por Ramsey só com portas (H–delay–Rz(φ)–H) | **SIM** | `Rz` é mudança de referência (virtual-Z), sem pulso. Ver §6.4. |
| **Fidelidade de estados de Bell** por tomografia de bases | **SIM** | Só portas + medida em 3 bases. É caracterização do dispositivo IBM. |
| Reprodução das Eqs. (2), (5), (9) e do tight-binding Kwant | **SIM, mas não na QPU** | É cálculo local (Python/Kwant), não hardware. É, na prática, **o único teste real das alegações do artigo**. |

### 5.3 A frase que tem de ficar clara

**Nenhuma alegação específica de arXiv:2603.06830 é testável no plano gratuito do IBM Quantum.**
O que é testável é a **camada de caracterização do dispositivo** — T1, T2\*, erro de leitura,
fidelidade de Bell — que é (a) pré-requisito para que qualquer número nosso seja credível e (b)
linha de base contra a qual uma futura alegação sobre o Fraunhofer qubit teria de ser comparada.

Testar T1 de um transmon IBM **não testa o artigo**. Não há nenhum resultado deste protocolo que
possa confirmar ou refutar a Eq. (5). Dizer o contrário seria exactamente o tipo de inflação que
este dossiê existe para evitar.

---

## 6. Protocolo de teste concreto (plano free, sem controlo de pulso)

### 6.0 Declaração prévia (não emendável)

> **Critérios declarados em 2026-12-01, antes de qualquer submissão de job.**
> O bloco de critérios abaixo é congelado e o seu SHA-256 (`decision_kernel.digest`) é registado no
> recibo **antes** do primeiro job. Qualquer alteração posterior é registada como **emenda
> datada**, e o resultado original mantém-se publicado ao lado do emendado. Nenhum critério pode ser
> ajustado depois de ver os dados.

### 6.1 Escopo declarado (o que este protocolo pode e não pode concluir)

- **Pode concluir:** se o pipeline de medida produz números estáveis e reprodutíveis; quais são os
  valores de T1, T2\*, erro de leitura e fidelidade de Bell do backend atribuído, no momento da
  execução.
- **Não pode concluir:** nada sobre o Fraunhofer qubit, sobre a Eq. (5), sobre poços triangulares ou
  sobre protecção contra ruído de carga.

### 6.2 Camadas e circuitos

Todas as instruções são de nível de porta. Nenhum pulso, nenhuma forma de onda. `delay` é a única
instrução "temporal" e é uma instrução de circuito standard.

**Camada A — validade do pipeline** (reutiliza `prototype/ibm_free_qpu.py`)

| Teste | Circuito | Ideal exacto (Fraction) |
|---|---|---|
| A1 | `X`, medir | `1`: 1 |
| A2 | `H`, medir | `0`,`1`: 1/2 cada |
| A3 | `H`,`CX`, medir 2 | `00`,`11`: 1/2 cada |
| A4 | `H`,`CX`,`CX`, medir 3 | `000`,`111`: 1/2 cada |

**Aviso de nomenclatura (armadilha real):** no `prototype/ibm_free_qpu.py` existente, `T1`…`T5` são
**etiquetas de testes** (T1 = circuito `X`), não tempos de relaxação. Neste dossiê `T1` e `T2*` são
sempre as grandezas físicas. Por isso a Camada A usa `A1…A4` e não `T1…T4`. O teste `T5` do script
(decisão do kernel Zephirum) fica de fora desta camada por não ser uma medida de dispositivo.

**Camada B — caracterização do dispositivo** (estende `prototype/ibm_device_char.py`)

| Teste | Circuito | Pontos | Shots/ponto |
|---|---|---|---|
| B1 erro de leitura | (vazio)+medir ; `X`+medir | 2 | 4096 |
| B2 T1 | `X` → `delay(t)` → medir, t ∈ {0, 4, 8, 16, 32, 64, 128, 256} µs | 8 | 1024 |
| B3 T2\* | `H` → `delay(τ)` → `Rz(φ)` → `H` → medir, τ ∈ {0, 10, 25, 50, 100} µs, φ = 2πk/8 | 40 | 1024 |
| B4 Bell | `H`,`CX` e medir em ZZ / XX / YY | 3 | 4096 |

Total: **57 circuitos** (4 + 2 + 8 + 40 + 3) e **~74.000 shots** (4.096 + 8.192 + 8.192 + 40.960 +
12.288), agrupados em **5 jobs** (A, B1, B2, B3, B4). Runtime de QPU na ordem dos segundos — o
constrangimento real é a fila, não os 600 s/28 dias.

Justificação do desenho do B3 (o passo menos óbvio): depois do primeiro `H`, o estado é
(|0⟩ + e^{−iδτ}|1⟩)/√2, onde δ é a desafinação residual. Varrendo **φ** a τ fixo obtém-se
P(1) = (1 − cos(φ − δτ))/2 — uma franja cujo **contraste** mede a decoerência e cuja **fase** absorve
δ. Assim não é preciso conhecer δ nem calibrar pulsos. `[PLATAFORMA]` `Rz` em hardware IBM é virtual-Z (mudança de
referência, duração zero), pelo que não acrescenta decoerência.

### 6.3 Snippet de referência (validado localmente com Qiskit 2.6.2)

Validado `[VERIF]`: os 53 circuitos da Camada B constroem-se e transpilam para um alvo só de portas
(`rz`, `sx`, `delay`, `measure`), com o `delay` preservado. Nenhuma instrução de pulso.

```python
from qiskit import QuantumCircuit
import math

DELAYS_US   = (0.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0, 256.0)   # T1
T2_DELAYS_US = (0.0, 10.0, 25.0, 50.0, 100.0)                    # T2*
PHASES = [2 * math.pi * k / 8 for k in range(8)]

def us_to_dt(us, dt_s, gran=8):
    """µs -> dt, arredondado a múltiplos de 8 dt (requisito dos backends IBM)."""
    return max(int(round(us * 1e-6 / dt_s / gran)) * gran, 0)

def build_circuits(dt_s):
    c = {}
    q = QuantumCircuit(1, 1); q.measure(0, 0); c["ro_0"] = q
    q = QuantumCircuit(1, 1); q.x(0); q.measure(0, 0); c["ro_1"] = q

    for us in DELAYS_US:                                  # B2: T1
        q = QuantumCircuit(1, 1); q.x(0)
        d = us_to_dt(us, dt_s)
        if d: q.delay(d, 0, unit="dt")
        q.measure(0, 0); c[f"t1_{us:g}us"] = q

    for us in T2_DELAYS_US:                               # B3: T2* (só portas)
        for k, ph in enumerate(PHASES):
            q = QuantumCircuit(1, 1); q.h(0)
            d = us_to_dt(us, dt_s)
            if d: q.delay(d, 0, unit="dt")
            q.rz(ph, 0); q.h(0); q.measure(0, 0)
            c[f"t2_{us:g}us_ph{k}"] = q

    for basis in ("ZZ", "XX", "YY"):                      # B4: Bell
        q = QuantumCircuit(2, 2); q.h(0); q.cx(0, 1)
        if basis in ("XX", "YY"): q.h(0); q.h(1)
        if basis == "YY":         q.sdg(0); q.sdg(1)
        q.measure([0, 1], [0, 1]); c[f"bell_{basis}"] = q
    return c
```

Pré-condições a verificar em execução (e a registar no recibo): `'delay' in
backend.supported_instructions`; `backend.dt` (usado em `us_to_dt`); `backend.target` para confirmar
que não há instruções de pulso necessárias.

### 6.4 Estatística (números declarados, não estimados no fim)

Erro binomial σ = √(p(1−p)/n) `[VERIF]`:

| n | σ em p = 0.5 | σ em p = 0.05 | 95% CI em p = 0.05 |
|---|---|---|---|
| 1024 | 1.56 pp | 0.68 pp | ± 1.33 pp |
| 4096 | 0.78 pp | 0.34 pp | ± 0.67 pp |

- **B1 (4096 shots/ponto):** um erro de leitura de 5% é medido com 95% CI de ± 0.67 pp — suficiente
  para o limiar de 5% ser interpretável, não apenas ruído.
- **B2 (1024 shots × 8 delays):** Monte Carlo próprio `[VERIF]` (400 réplicas, T1 = 100/150/250 µs)
  dá σ(T1)/T1 ≈ 3–5% (16–84%), **sem viés** quando a linha de base de leitura é subtraída.
- **B3 (1024 shots × 8 fases):** σ do contraste ≈ √(2/(8·1024)) ≈ 1.6 pp por delay.
- **B4 (4096 shots × 3 bases):** σ(⟨P⟩) ≤ 1,56 pp por base (limite superior); ≈ 0,8 pp para
  correlações típicas |⟨P⟩| ≈ 0,85, que é o regime de um backend saudável.

### 6.5 Critérios de aceitação (congelados antes da execução)

```json
{
  "declared_at": "2026-12-01",
  "amendable": false,
  "A_pipeline": {
    "tvd_max": 0.10,
    "forbidden_outcomes_max": 0.05,
    "rule": "por circuito; se falhar, o pipeline de medida NAO e usado para B"
  },
  "B1_readout": {
    "e0_max": 0.05,
    "e1_max": 0.05,
    "report_ci": true,
    "on_fail": "reportar RUIM com valor e CI; nao esconder; nao repetir ate passar"
  },
  "B2_t1": {
    "min_valid_points": 6,
    "r2_min_logspace": 0.80,
    "require_monotone_decay_first5": true,
    "baseline_subtraction": "subtrair e0 medido em B1 antes do ajuste log-linear",
    "pass_fail_on_value": false,
    "note": "T1 e propriedade do dispositivo; nao ha aprovacao por valor"
  },
  "B3_t2star": {
    "contrast_at_tau0_min": 0.20,
    "r2_min_logcontrast": 0.80,
    "min_valid_delays": 4,
    "on_fail": "reportar 'T2* nao resolavel neste backend', nao um valor"
  },
  "B4_bell": {
    "fidelity_reported": "F = (1 + <XX> - <YY> + <ZZ>)/4",
    "healthy_threshold": 0.90,
    "on_below_threshold": "reportar valor medido; nao e falha do artigo"
  },
  "global": {
    "no_mitigation_claimed": true,
    "single_backend_snapshot": true,
    "record": ["backend", "job_id", "shots", "counts", "timestamp_utc", "sha256_criteria", "sha256_receipt"]
  }
}
```

### 6.6 Limitações declaradas (a incluir no recibo, não em rodapé)

1. **Viés de leitura no ajuste de T1.** `[VERIF]` Monte Carlo: o ajuste log-linear ingénuo
   **sobrestima** T1 em **+5,1%** com erro de leitura de 2% e **+13,7%** com 5% (T1 = 150 µs), e
   **aumentar shots não corrige** — é viés sistemático, não estatístico. Com subtracção da linha de
   base e₀, o viés cai para ≤ 0,3%. **Por isso a subtracção é obrigatória em B2.**
2. **Sem controlo de pulso** ⇒ não há espectroscopia ⇒ **a anharmonicidade do transmon IBM não é
   medível** neste plano. A grandeza central do artigo fica fora de alcance.
3. **Sem fluxo, sem n_g, sem desenho de junção** ⇒ o mecanismo do artigo (média de Fraunhofer) não
   pode ser instanciado.
4. **`delay` tem granularidade de 8 dt** e dt varia por backend; a conversão µs → dt é feita com o
   `dt` real do backend, e o erro de arredondamento é registado.
5. **Fila e disponibilidade** do plano free não são controláveis; um backend diferente entre
   execuções torna os números não comparáveis.
6. **Sem mitigação de erros**; nenhuma vantagem quântica é alegada.
7. **T1/T2\*/fidelidade medidos são propriedade do dispositivo IBM**, não evidência a favor ou contra
   arXiv:2603.06830. O artigo não faz qualquer previsão sobre transmons de Al/AlOx.
8. **Um único snapshot temporal**: não mede deriva (drift) entre dias.

---

## 7. Questões abertas e limites do artigo

Ordenadas por impacto sobre a decisão de investir nesta linha.

**L1 — Ausência total de validação experimental.** Nenhum dispositivo, nenhuma medida, nenhum T1.
O artigo é uma previsão. O mecanismo (janela de fase ∝ Φ numa junção única) é plausível e bem
argumentado, mas o "Fraunhofer qubit" ainda não existe como objecto físico neste trabalho.

**L2 — O ruído de fluxo não é calculado — e é o risco óbvio.** A introdução usa o ruído de fluxo
como *motivação* para evitar o SQUID: `the SQUID loops introduce an additional sensitivity to flux
noise` (p. 1). Mas `[VERIF]` a expressão `flux noise` ocorre **uma única vez** em todo o artigo, e
**nunca** é calculada para o próprio Fraunhofer qubit. Ora: o artigo propõe operar um qubit
fluxo-sensível num ponto de fluxo não nulo (Φ ≲ Φ₀), na geometria que o próprio artigo simula
(L×W = 100 nm × 3 µm, Apêndice C). Sem
um cálculo de dephasing por ruído de fluxo (e sem T_φ), a alegação de que se ganha algo em relação
ao SQUID **não está fechada**. Esta é a lacuna mais séria e a primeira pergunta a fazer aos autores.

**L3 — Nenhuma análise de perdas.** `[VERIF]`: não há tratamento de perda dieléctrica,
quasipartículas (a palavra aparece só em referências e no sentido de Bogoliubov no Apêndice A), ou
vórtices (só no título da ref. [20]). Uma junção larga em campo perpendicular é, à partida, um
habitat natural de vórtices. O artigo não discute aprisionamento de vórtices nem histerese.

**L4 — A janela de validade é estreita e o próprio artigo o admite.** O regime triangular exige
ϕ_T = π(1 − Φ/Φ₀) → 0 **e** Ẽ_J ≫ E_C para manter a insensibilidade a carga. Estas duas condições
empurram em sentidos opostos quando Φ → Φ₀ (o poço torna-se raso). O texto diz: `there is good
agreement when Φ is close to Φ₀ but still not the Cooper pair box` (p. 3) — ou seja, a concordância
existe numa faixa que **não é delimitada quantitativamente**. Não há mapa do "espaço de operação"
(Φ/Φ₀, Ẽ_J/E_C) onde todas as condições valem simultaneamente.

**L5 — A "optimização" do abstract não é realizada.** §C10. Não há função de mérito nem ponto óptimo
calculado. A afirmação `optimally balanced` é enquadramento, não resultado.

**L6 — Desordem: um único ponto de amostragem.** `U = 3µ` ⇒ `l₀ ≈ 13 nm < L = 100 nm` (regime
difusivo). Não há varrimento de U, nem estudo de escala, e o número de realizações não é declarado
(`several`, Fig. 4). A conclusão de que a desordem "confere vantagem estratégica" (p. 4) é
qualitativa e apoiada num único nível de desordem.

**L7 — Temperatura e quasipartículas fora do modelo.** `[VERIF]` `temperature` só aparece no título
de uma referência: não há qualquer menção a temperatura finita, e o formalismo usado (junção curta,
estados de Andreev, três níveis 0/1/2) não inclui ocupação térmica nem envenenamento por
quasipartículas. A validade a temperatura de operação de um refrigerador de diluição é uma
extrapolação, não um resultado do artigo.

**L8 — Generalização da Eq. (5) para uma distribuição {T_p}.** A fórmula perturbativa é de um único
T. Para uma distribuição (o caso realista, e o que o tight-binding produz) o artigo só dá resultados
numéricos, sem expressão analítica. A "composição" dos dois limites é reconhecida como não
capturável por nenhum deles isoladamente (p. 4).

**L9 — Comparação quantitativa com [23] ausente.** Diz-se `consistent with recent findings in
flux-frustrated gatemons [23]`, mas não se comparam números (nem α, nem Φ/Φ₀ do sweet spot, nem
rácios Ẽ_J/E_C). A consistência é afirmada, não demonstrada.

**L10 — Ambiguidade textual do raio de ciclotrão** (Apêndice A, p. 6). Ver §3.5. `[INCERTO]`

**O que o artigo faz bem** (para equilíbrio): a derivação da janela de fase a partir da fase de
Peierls é limpa e reprodutível; a Eq. (5) tem os limites correctos (T = 1 → −E_C/4; T = 0 → −E_C);
a Eq. (9) é internamente consistente com os zeros de Airy declarados (Anexo A); e o artigo
**declara** onde a sua própria aproximação falha (C5), o que é sinal de honestidade técnica.

---

## Anexo A — Verificações aritméticas independentes `[VERIF]`

Não são alegações do artigo; são checagens que qualquer revisor pode repetir.

**A.1 — Constante η da Eq. (9).**
Com x₀ = 1.0188, x₁ = 2.3381, x₂ = 3.2482 e η = 4^{1/3}(x₂ − 2x₁ + x₀):

```
4^(1/3)              =  1.587401052
x2 - 2*x1 + x0       = -0.409200000
eta                  = -0.649565...   (artigo: -0.6496)   ✔
```

**A.2 — Limites da Eq. (5).** Com E_C/h = 200 MHz:

| T | α_pert(Φ=0) | α_pert(Φ/Φ₀=0.9) |
|---|---|---|
| 1.0 | −0.0500 GHz (= −E_C/4) | −0.0500 GHz (independente de Φ) ✔ |
| 0.9 | −0.0650 GHz | −1.0574 GHz |
| 0.8 | −0.0800 GHz | −0.6722 GHz |
| 0.0 | −0.2000 GHz (= −E_C) | −0.2000 GHz |

Os dois casos-limite coincidem com a física conhecida do transmon: T = 1 dá −E_C/4 (o texto afirma-o
explicitamente) e T = 0 dá −E_C (o valor padrão do transmon puro; o artigo não o afirma, é a nossa
checagem). A Eq. (5) cresce **monotonamente** em |α| com Φ e diverge quando Φ → Φ₀ (para T = 0.9:
−0,065 → −1,06 → −1,55 GHz em Φ/Φ₀ = 0 / 0,9 / 1,0) — precisamente o motivo pelo qual a teoria de
perturbação deixa de valer nesse limite, como o artigo declara em p. 3. O comportamento
**não-monotónico** existe apenas em α_tri, Eq. (9), e o artigo explica-o: `The nonmonotonic behavior
of α tri(Φ) follows from the evolution of the potential with flux` (p. 3). Não confundir as duas.

**A.3 — Escala de Ẽ_J e da frequência.** No limite Φ → 0, a Eq. (7) dá Ẽ_J → NΔ/2. Com N = 20 e
Δ/h = 50.7 GHz: Ẽ_J/h ≈ 507 GHz, Ẽ_J/E_C ≈ 2535, e a aproximação transmon
E₀₁ ≈ √(8 E_J E_C) ≈ **28.5 GHz** — coerente com a ordem de grandeza do eixo da Fig. 2. Isto mostra
que os parâmetros declarados são mutuamente consistentes. (Derivação nossa; o artigo não apresenta
este número.)

**A.4 — Monte Carlo do ajuste de T1** (400 réplicas, ruído binomial-normal, grelha de delays do §6.2):

| T1 real | erro leitura | shots | mediana obtida | viés |
|---|---|---|---|---|
| 100 µs | 0% | 1024 | 100.2 µs | +0.2% |
| 100 µs | 2% | 4096 | 108.9 µs | **+8.9%** |
| 100 µs | 5% | 4096 | 122.6 µs | **+22.6%** |
| 150 µs | 2% | 4096 | 157.6 µs | +5.1% |
| 150 µs | 5% | 4096 | 170.6 µs | +13.7% |
| 150 µs | 5% | 4096, **com subtracção de e₀** | 150.3 µs | **+0.2%** |

Conclusão operacional: **aumentar shots não corrige o viés de leitura**; subtrair a linha de base
corrige. É a razão de ser do critério `baseline_subtraction` em §6.5.

---

## Anexo B — Como reproduzir esta auditoria

```bash
# 1) Proveniência
sha256sum quantum/ma2026_fraunhofer.txt quantum/ma2026_fraunhofer.pdf
python3 -c "d=open('quantum/ma2026_fraunhofer.txt','rb').read(); print(len(d), len(d.decode('utf-8')))"

# 2) Contagem de páginas + extracção página-a-página (pip install pypdf)
python3 -c "from pypdf import PdfReader; r=PdfReader('quantum/ma2026_fraunhofer.pdf'); \
print(len(r.pages)); [print('--- p',i+1, (p.extract_text() or '')[:200]) for i,p in enumerate(r.pages)]"

# 3) Auditoria negativa (Secção 4) — deve devolver 0 para todos
for t in experiment measur fabricat sample data T1 T2 dephas; do
  printf '%-12s %s\n' "$t" "$(python3 -c "
from pypdf import PdfReader;import re,sys
t=' '.join((p.extract_text() or '') for p in PdfReader('quantum/ma2026_fraunhofer.pdf').pages)
print(len(re.findall(sys.argv[1], t, re.I)))" "$t")"
done
```

---

## Anexo C — Resumo de uma linha por secção

| § | Conclusão |
|---|---|
| 1 | arXiv:2603.06830v1, 6/10 Mar 2026, 8 pp., 6 autores (UW–Madison, NYU, UMD/LPS, EPFL) — **teórico**. |
| 2 | 10 alegações com citação; a mais fraca é C10 ("optimally balanced", sem optimização). |
| 3 | Média de Fraunhofer sobre janela 2πΦ/Φ₀ → poço triangular → α_tri ∝ (Ẽ_J/E_C)^{2/3}; validado por Kwant. |
| 4 | **Zero** ocorrências de experiment/measure/fabricate/sample/data/T1/T2/dephasing. Não há dispositivo. |
| 5 | Nada do artigo é testável no plano free; T1/T2\*/readout/Bell são testáveis mas são do dispositivo IBM. |
| 6 | 57 circuitos, ~74k shots, 5 jobs, critérios congelados antes da execução, viés de leitura tratado. |
| 7 | Lacunas principais: sem validação experimental (L1), sem cálculo de ruído de fluxo (L2), sem perdas (L3). |
