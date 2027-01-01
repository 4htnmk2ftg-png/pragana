# Personal Authentication Architecture (PAA)

**Concept author:** Daniel Wanderley Pragana  
**Origin:** Recife, Pernambuco, Brazil  
**Date of public proposal:** 2026-12-31 (America/Recife)  
**Version:** 0.1 — research concept, not a production authentication standard

## Abstract

Personal Authentication Architecture (PAA) proposes an optional, user-configurable layer of authentication inspired by the intuitive logic of personal security questions. Rather than relying on discoverable biographical facts, users could define private ordered secrets, personal associations and context-sensitive challenges. The objective is to investigate whether this combination improves usable security, especially under partial credential compromise, without weakening existing protections.

The proposal integrates **Sequential Dual-Secret Authentication (SDSA)** and **Randomized Identity Challenge (RIC)**.

## 1. Sequential Dual-Secret Authentication (SDSA)

- A user may configure two or more ordered secret components, including configurable numeric PIN lengths.
- Order is mandatory: (A, B) is not generally equivalent to (B, A).
- A prototype may study both identical and distinct components, but production design should discourage repeated or correlated secrets because these reduce effective entropy.
- The interface should return a single generic authentication outcome, with no indication of which component was correct and no distinguishable intermediate response or timing.
- Use a unified attempt budget, abuse controls and independently protected credential components where justified by the threat model. Avoid any design that turns partial guessing into cheaper independent tests.
- Where reliable evidence of a component's compromise exists, alert the user through a trusted channel and evaluate selective replacement after secure reauthentication. Never claim a credential is uncompromised simply because it has not been found in known exposure databases.

### Security baseline

For independent uniformly random decimal digits, two ordered four-digit secrets have 10^4 × 10^4 = 10^8 possible pairs (about 26.6 bits), equivalent to a single uniformly random eight-digit secret. A design that leaks per-stage success or exposes separate offline verifiers may be substantially weaker. Any claimed advantage must therefore be attributed to demonstrably effective compartmentalization, recovery or abuse controls, not the mere splitting of a password.

## 2. Personal logic and adaptive challenges

The inspiration is traditional personal security questions, but an answer need not be a true fact about the user. It can be a privately chosen association, provided it meets strength and usability requirements.

Optional trusted-device or contextual signals may inform step-up authentication. Avoid relying on location or personal facts as a secret. Personal prompts must never become a weaker recovery path.

## 3. Randomized Identity Challenge (RIC)

A randomized identity-decoy prompt may occasionally appear:

> Are you [random fictional name]?

Example: “Are you Ricardo Almeida?”

The originating hypothesis is that a legitimate human noticing an incongruent identity may reject the prompt and retry, whereas some rigid automated login scripts may be less likely to recognize the mismatch and respond appropriately.

### Proposed experiment

Compare legitimate users, simple scripted automation and adaptive AI-driven agents. Measure rejection/retry patterns, completion rates, latency, false positives and false negatives. Include accessibility and multilingual testing.

RIC is at most a supplementary behavioral risk signal, not proof that a user is human or a standalone identity factor. Bots can recognize or hard-code the expected response, and humans may be confused. The decoy must not reveal a real account identity, account existence, credential correctness or hidden personal information. It must not grant access, reduce MFA requirements or create a denial-of-service opportunity.

## 4. Evaluation and safeguards

Evaluate against a strong baseline using established phishing-resistant passkeys and appropriate MFA. Compare:

- Online guessing and credential stuffing resistance.
- Partial compromise, offline exposure and correlated-secret scenarios.
- Phishing, social engineering and adaptive automation.
- Authentication reliability, recovery, time to login and user burden.
- Verified exposure notification and selective credential replacement.
- Privacy, accessibility and side-channel resistance.

No production rollout or security superiority is claimed. This concept is not a replacement for passkeys, established MFA or secure recovery, and requires independent review before deployment.

## 5. Attribution

The concepts and research directions described here are attributed to **Daniel Wanderley Pragana**. This public record documents the proposal and its version history; it does not establish patent rights, verified novelty, or an exclusive legal claim to general authentication techniques.

Suggested citation: Pragana, Daniel Wanderley. *Personal Authentication Architecture (PAA): Sequential Dual-Secret Authentication and Randomized Identity Challenge*. Research proposal, v0.1, 31 December 2026.

---

## Resumo em português

A PAA propõe que a lógica das perguntas pessoais inspire uma autenticação personalizável, sem depender de fatos biográficos descobríveis. Inclui a configuração de segredos em sequência (com ordem obrigatória), alertas de comprometimento comprovado, substituição seletiva e perguntas com identidades fictícias aleatórias para estudar diferenças comportamentais entre usuários legítimos e automação. A hipótese é experimental: dividir uma senha não aumenta automaticamente sua entropia e a pergunta aleatória não distingue humanos de robôs de maneira confiável por si só.
