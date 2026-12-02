# Álgebra Linear Computacional — Lista de Exercícios nº 4 (Scripts em Python)

Este repositório contém as implementações em Python referentes às questões computacionais (**2ª Questão** e **5ª Questão**) da Lista 4 de Álgebra Linear Computacional (EE 600200).

## Estrutura dos scripts

- `questao_02.py` — Implementação da Eliminação de Gauss com Pivoteamento Parcial (`ludecomp`, baseada em `[FORD, Algorithm 11.2]`) e comparação com `scipy.linalg.lu`.
- `questao_05.py` — Implementação da Decomposição $QR$ por Gram-Schmidt Modificado (`modqrgrsch`, baseada em `[FORD, Algorithm 14.3]`), resolução de `[FORD, Exercício 14.15]` e comparação com `numpy.linalg.qr`.

## Requisitos

- **Python 3.11.9** (ou superior)
- Bibliotecas: `numpy` e `scipy`

## Instalação do ambiente (PowerShell)

Abra o PowerShell na pasta raiz do projeto:

```powershell
cd C:\path_to_your_project
```

Verifique a versão do Python:

```powershell
python --version
```

### Opção 1 — Instalação direta no ambiente atual

```powershell
python -m pip install numpy scipy
```

### Opção 2 — Ambiente virtual isolado (opcional)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install numpy scipy
```

*(Caso o PowerShell bloqueie a execução de scripts ao ativar o ambiente virtual, execute antes: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.)*

## Como executar os scripts (PowerShell)

A partir da raiz do projeto:

### 2ª Questão (Fatoração LU com Pivoteamento Parcial)

```powershell
python .\questao_02.py
```

O script executa a fatoração $PA = LU$ via `ludecomp(A)` e compara os fatores $P$, $L$ e $U$ com `scipy.linalg.lu(A)` (que adota $A = P_{\text{SciPy}} L U$, de modo que $P_{\text{SciPy}} = P^{\mathrm{T}}$) para:
1. Uma matriz $3 \times 3$ com permutação não simétrica ($P \neq P^{\mathrm{T}}$);
2. Uma matriz aleatória $5 \times 5$ (com semente fixa para reprodutibilidade).

### 5ª Questão (Decomposição QR por Gram-Schmidt Modificado)

```powershell
python .\questao_05.py
```

O script aplica `modqrgrsch(A)` à matriz $6 \times 6$ do Exercício 14.15 `[FORD]`, exibe a base ortonormal (colunas de $Q$) e a matriz triangular superior $R$, e compara os erros de reconstrução ($\|A - QR\|_\infty$), ortonormalidade ($\|Q^{\mathrm{T}}Q - I\|_\infty$) e diferença direta frente a `numpy.linalg.qr(A)` (após alinhamento dos sinais da diagonal de $R$).

---

## Declaração de Uso de Inteligência Artificial

Os scripts `questao_02.py` e `questao_05.py`, bem como este arquivo `Readme.md`, foram desenvolvidos com a utilização do **Google Antigravity** empregando o modelo **Gemini 4 Neon**.
