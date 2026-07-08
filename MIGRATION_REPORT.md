# Migration Report

## 1. Architectural Analysis (C4 Level 2 Container)
Below is the architectural mapping of the microservice decoupling:
- **Legacy Monolith Engine** shifted completely into distributed decoupled modules.
- **Factory Container**: Dynamically orchestrates service lookup without explicit code coupling.

### Three Identified "Code Smells" in Legacy Code
1. **God Object**: Single module processing authorization, encryption, and mathematical transformation.
2. **Hardcoded Coupling**: Tight structural bindings between data intake streams and specific computation steps.
3. **Lack of Interface Abstraction**: Code base directly instantiated utilities rather than interacting via strategies.

## 2. Cryptographic Handshake Explanation (JWT Auth)
Our token system follows standard asymmetric/symmetric cryptographics:
1. Client sends authorization requests with credentials.
2. Server verifies identity and issues a payload signed using a secret key and a hash function (`HS256`).
3. Subsequent microservice actions pass this token inside headers; internal verification parsing authenticates claims instantly statelessly without querying database systems repeatedly.