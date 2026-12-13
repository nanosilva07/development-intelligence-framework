# GOV-14 v1.0 — Integration Intelligence

Aprovado em 13/12/2026 — 48/48 requisitos.

1. Definir os requisitos de integração antes da implementação.
2. Selecionar protocolos conforme a finalidade e criticidade da comunicação.
3. Padronizar contratos e formatos de troca de informações.
4. Centralizar regras compartilhadas de integração.
5. Utilizar adaptadores para reduzir dependência de fornecedores quando vantajoso.
6. Versionar contratos e interfaces de integração.
7. Preservar compatibilidade entre versões quando necessária.
8. Documentar dependências e limitações das integrações.
9. Utilizar APIs documentadas e contratos verificáveis.
10. Validar dados recebidos e enviados por integrações.
11. Suportar webhooks quando tecnicamente adequados.
12. Suportar comunicação em tempo real quando exigida pelos requisitos.
13. Utilizar mensageria e processamento assíncrono quando vantajoso.
14. Suportar comunicação de áudio e vídeo quando autorizada e necessária.
15. Suportar integração com dispositivos e sensores quando aplicável.
16. Controlar sincronização de informações entre serviços e dispositivos.
17. Autenticar e autorizar acessos às integrações conforme o risco.
18. Aplicar o princípio do menor privilégio às credenciais de integração.
19. Proteger credenciais, tokens e chaves fora do código-fonte.
20. Utilizar comunicação criptografada conforme os requisitos de segurança.
21. Validar autenticidade de webhooks e proteger contra repetição indevida de eventos.
22. Restringir destinos, origens e operações externas conforme as permissões aprovadas.
23. Proteger informações confidenciais durante transmissão e armazenamento.
24. Impedir que agentes utilizem integrações para contornar controles de segurança.
25. Definir limites de tempo para requisições externas.
26. Controlar novas tentativas com limites e intervalos adequados.
27. Implementar idempotência em operações que possam gerar duplicidades.
28. Utilizar Circuit Breaker quando a criticidade justificar.
29. Controlar filas e mensagens não processadas quando aplicável.
30. Prevenir ciclos de comunicação e processamento redundante.
31. Implementar degradação controlada quando integrações externas estiverem indisponíveis.
32. Manter procedimentos de recuperação e reconciliação de informações.
33. Monitorar disponibilidade e latência das integrações relevantes.
34. Registrar falhas de comunicação sem expor informações confidenciais.
35. Manter rastreabilidade das operações entre serviços quando aplicável.
36. Executar testes de contratos e compatibilidade.
37. Testar comportamentos durante falhas e indisponibilidade de serviços externos.
38. Utilizar ambientes isolados e dados fictícios em testes quando necessário.
39. Validar impactos de alterações nas integrações existentes.
40. Integrar as verificações de integração ao Quality Gate Engine.
41. Auditar licenças, dependências e permissões das ferramentas de integração.
42. Priorizar protocolos abertos e alternativas gratuitas compatíveis.
43. Monitorar consumo, limites e custos de APIs externas.
44. Proibir contratação de APIs ou serviços pagos sem autorização explícita.
45. Exigir autorização para operações externas conforme sua criticidade e as políticas aprovadas.
46. Documentar riscos de dependência e indisponibilidade de fornecedores.
47. Exigir evidências de segurança, compatibilidade e recuperação antes da liberação.
48. Validar o Integration Hub em projeto fictício e isolado antes da utilização real.

A aprovação documental não comprova implementação ou homologação e não autoriza despesas ou instalação de dependências.
