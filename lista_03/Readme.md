# Lista de Exercícios 3 — Álgebra Linear Computacional (Scripts em Python)

Este repositório contém as implementações em Python referentes à **2ª Questão** e à **5ª Questão** da Lista de Exercícios nº 3 de Álgebra Linear Computacional, baseadas no livro *Numerical Linear Algebra with Applications* (William Ford).

---

## Estrutura de Arquivos

- `Questao_02/questao_02.py`: Implementação do **Exercício 9.18** (Problema 9.9 e Definição 6.4) — função `crossprod(u, v)` para cálculo do produto vetorial em $\mathbb{R}^3$ e verificação de $u \times v$, $v \times u$, $\langle u \times v, u \rangle$ e $\langle v \times u, v \rangle$.
- `Questao_05/questao_05.py`: Implementação do **Exercício 10.21** — função `wilkinson_bidiagonal(n)` com `numpy.diag`, análise e gráfico do número de condicionamento para ordens $1$ a $15$, e cálculo dos autovalores da matriz $20 \times 20$ antes e após perturbação de $10^{-10}$ na posição $A(20, 1)$.

---

## Pré-requisitos e Instalação do Ambiente (PowerShell)

Os scripts foram desenvolvidos e testados em **Python 3.11.9** e utilizam exclusivamente a biblioteca **NumPy**.

### 1. Verificar a instalação do Python
Abra o **PowerShell** e verifique se o Python está disponível:
```powershell
python --version
```

### 2. (Opcional) Criar e ativar um ambiente virtual
Caso deseje executar em um ambiente virtual isolado, execute na pasta raiz do projeto (`ALC-Lista3`):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(Nota: se o PowerShell bloquear a execução do script de ativação, execute antes `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`).*

### 3. Instalar a biblioteca necessária (`numpy`)
No **PowerShell**, instale o `numpy` utilizando o `pip`:
```powershell
python -m pip install numpy
```

---

## Como Executar os Scripts (PowerShell)

A partir da pasta raiz do projeto (`C:\Users\leona\Documents\AntigravityProjects\ALC-Lista3`), execute no **PowerShell**:

### Executar a 2ª Questão
```powershell
python .\questao_02.py
```

### Executar a 5ª Questão
```powershell
python .\questao_05.py
```

---

## Declaração de Uso de Inteligência Artificial

Os scripts `questao_02.py` e `questao_05.py`, bem como este arquivo `Readme.md`, foram desenvolvidos com a utilização do **Google Antigravity** empregando o modelo **Gemini 4 Argon**.
