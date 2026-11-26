# Testes de treino - Matemática Discreta

Inspirados no formato do Teste 1 de 2025: 8 questões, 20 valores e conteúdos de lógica proposicional, lógica de primeira ordem, semântica e dedução natural. Sugestão: 1h30 por teste. Nas perguntas de escolha múltipla, não há penalização por respostas erradas.

---

# Teste de treino 1

## 1. Lógica proposicional (3 valores)

**a)** (2 valores) Completa a tabela de verdade. Considera as linhas pela ordem indicada.

| p | q | r | p ∨ q | q ∧ ¬r | (p ∨ q) → (q ∧ ¬r) | ((p ∨ q) → (q ∧ ¬r)) → r |
|---|---|---|---|---|---|---|
| V | V | V | | | | |
| V | V | F | | | | |
| V | F | V | | | | |
| V | F | F | | | | |
| F | V | V | | | | |
| F | V | F | | | | |
| F | F | V | | | | |
| F | F | F | | | | |

**b)** (1 valor) A fórmula na última coluna é: tautologia, contradição ou satisfazível mas não tautologia?

## 2. Formas normais (2 valores)

Encontra uma forma normal conjuntiva equivalente a `(p ∧ ¬q) → (r ∨ p)`. Mostra os passos.

## 3. Consequência semântica (1,5 valores)

Seja Γ = `{∀x(P(x) → Q(x)), P(a)}`. Quais das seguintes fórmulas são consequências semânticas de Γ? Assinala todas as corretas.

A. `Q(a)`  
B. `∀x Q(x)`  
C. `∃x P(x)`

## 4. Variáveis livres e ligadas (1,5 valores)

Na fórmula `∀x(P(x,y) → ∃y(R(x,y) ∧ S(z)))`, indica todas as ocorrências livres e ligadas, identificando a variável correspondente em cada ocorrência.

## 5. Equivalência de fórmulas (2 valores)

As fórmulas `∀x(P(x) → Q(x))` e `(∀xP(x)) → (∀xQ(x))` são equivalentes? Justifica a resposta com um argumento semântico ou um contraexemplo.

## 6. Modelos (3 valores)

Considera `φ = ∀xP(x) → ∃xP(x)`.

**a)** Dá uma estrutura A tal que `A ⊨ φ`.  
**b)** Dá uma estrutura B tal que `B ⊭ φ`.

Em ambos os casos especifica o domínio e a interpretação de P.

## 7. Consequência sintática (2 valores)

Se Γ `⊢ φ` e Γ `⊢ ψ`, então Γ `⊢ φ ∧ ψ`? Justifica, indicando a regra ou as regras de dedução natural usadas.

## 8. Dedução natural (5 valores)

Usando Fitch, deriva as conclusões abaixo e anota as regras em cada passo.

**a)** `p → (q ∨ r), p, ¬q ⊢ r` (2 valores)  
**b)** `∀x(P(x) → Q(x)), ∀xP(x) ⊢ ∀xQ(x)` (3 valores)

---

# Teste de treino 2

## 1. Lógica proposicional (3 valores)

**a)** (2 valores) Completa a tabela.

| p | q | r | p → r | ¬q ∨ r | (p → r) ∧ (¬q ∨ r) | ((p → r) ∧ (¬q ∨ r)) → q |
|---|---|---|---|---|---|---|
| V | V | V | | | | |
| V | V | F | | | | |
| V | F | V | | | | |
| V | F | F | | | | |
| F | V | V | | | | |
| F | V | F | | | | |
| F | F | V | | | | |
| F | F | F | | | | |

**b)** (1 valor) Classifica a fórmula da última coluna como tautologia, contradição ou satisfazível mas não tautologia.

## 2. Formas normais (2 valores)

Encontra uma forma normal conjuntiva equivalente a `¬(p ∨ q) → (r ∧ ¬p)`. Mostra os passos.

## 3. Consequência semântica (1,5 valores)

Seja Γ = `{∀x(R(x) → P(x)), R(a), ¬P(b)}`. Quais são consequências semânticas de Γ?

A. `P(a)`  
B. `∃x R(x)`  
C. `R(b)`

## 4. Variáveis livres e ligadas (1,5 valores)

Na fórmula `∃x∀y((P(x,y) ∧ Q(z)) → R(y,w))`, indica as variáveis livres e as variáveis ligadas. Identifica também o quantificador que liga cada ocorrência ligada.

## 5. Equivalência de fórmulas (2 valores)

As fórmulas `∃x(P(x) ∧ Q(x))` e `(∃xP(x)) ∧ (∃xQ(x))` são equivalentes? Justifica com uma demonstração ou um contraexemplo.

## 6. Modelos (3 valores)

Considera `φ = ∃xP(x) → ∀xP(x)`.

**a)** Dá uma estrutura A tal que `A ⊨ φ`.  
**b)** Dá uma estrutura B tal que `B ⊭ φ`.

Especifica o domínio e a interpretação de P.

## 7. Consequência sintática (2 valores)

Se Γ `⊢ φ → ψ` e Γ `⊢ φ`, então Γ `⊢ ψ`? Justifica com a regra de dedução natural adequada.

## 8. Dedução natural (5 valores)

Usando Fitch, deriva as conclusões abaixo e anota as regras em cada passo.

**a)** `p → q, q → r, p ⊢ r` (2 valores)  
**b)** `∀x(P(x) → Q(x)), ∃xP(x) ⊢ ∃xQ(x)` (3 valores)

---

# Teste de treino 3

## 1. Lógica proposicional (3 valores)

**a)** (2 valores) Completa a tabela.

| p | q | r | p ∧ ¬q | q → r | (p ∧ ¬q) → (q → r) | ((p ∧ ¬q) → (q → r)) → ¬r |
|---|---|---|---|---|---|---|
| V | V | V | | | | |
| V | V | F | | | | |
| V | F | V | | | | |
| V | F | F | | | | |
| F | V | V | | | | |
| F | V | F | | | | |
| F | F | V | | | | |
| F | F | F | | | | |

**b)** (1 valor) Classifica a fórmula da última coluna como tautologia, contradição ou satisfazível mas não tautologia.

## 2. Formas normais (2 valores)

Encontra uma forma normal conjuntiva equivalente a `(p → q) ∧ ¬(r → p)`. Mostra os passos.

## 3. Consequência semântica (1,5 valores)

Seja Γ = `{∀x(P(x) ∨ Q(x)), ¬Q(a)}`. Quais são consequências semânticas de Γ?

A. `P(a)`  
B. `∀x P(x)`  
C. `∃x Q(x)`

## 4. Variáveis livres e ligadas (1,5 valores)

Na fórmula `∀x(P(x,z) → ∃y(Q(x,y) ∧ R(y,w)))`, indica as variáveis livres e ligadas e identifica o quantificador que liga cada ocorrência ligada.

## 5. Equivalência de fórmulas (2 valores)

As fórmulas `∀x(P(x) ∧ Q(x))` e `(∀xP(x)) ∧ (∀xQ(x))` são equivalentes? Justifica a resposta.

## 6. Modelos (3 valores)

Considera `φ = ∀xP(x) ∧ ∃x¬P(x)`.

**a)** Dá uma estrutura A tal que `A ⊨ φ`, se existir.  
**b)** Dá uma estrutura B tal que `B ⊭ φ`.

Explica brevemente as tuas escolhas.

## 7. Consequência sintática (2 valores)

Se Γ `⊢ φ` e Θ `⊢ ψ`, então Γ ∪ Θ `⊢ φ ∧ ψ`? Justifica usando monotonicidade e regras de introdução da conjunção.

## 8. Dedução natural (5 valores)

Usando Fitch, deriva as conclusões abaixo e anota as regras em cada passo.

**a)** `p ∨ q, ¬p ⊢ q` (2 valores)  
**b)** `∀x(P(x) → Q(x)), ∀x(Q(x) → R(x)), ∃xP(x) ⊢ ∃xR(x)` (3 valores)

