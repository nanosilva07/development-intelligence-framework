# GOV-18 v1.0 — Versioning, Backup & Recovery Intelligence

Aprovado em 13/12/2026 — 48/48 requisitos.

1. Definir uma política de versionamento antes da implementação.
2. Utilizar controle de versões para código, documentação e configurações aplicáveis.
3. Adotar versionamento semântico quando adequado ao projeto.
4. Manter histórico rastreável das alterações realizadas.
5. Identificar versões experimentais, candidatas e homologadas.
6. Preservar versões anteriores conforme a política de retenção.
7. Manter versionamento independente entre framework, governança e projetos.
8. Registrar alterações relevantes em changelogs versionados.
9. Definir estratégia de branches proporcional à complexidade do projeto.
10. Proteger branches e versões estáveis contra alterações não autorizadas.
11. Utilizar commits com identificação e descrição coerentes.
12. Revisar diferenças de código antes da integração de alterações.
13. Preservar alterações legítimas ainda não commitadas pelo usuário.
14. Impedir operações destrutivas de Git sem autorização específica.
15. Utilizar ambientes ou branches isolados para alterações relevantes quando necessário.
16. Impedir publicação de credenciais e informações confidenciais no histórico de versões.
17. Estabelecer pontos de recuperação proporcionais ao risco das alterações.
18. Registrar o estado inicial antes de alterações estruturais ou críticas.
19. Preservar configurações, dependências e informações necessárias à recuperação.
20. Associar checkpoints aos requisitos e alterações autorizadas.
21. Verificar integridade dos pontos de recuperação relevantes.
22. Manter mecanismos de reversão que preservem alterações legítimas.
23. Impedir agentes de excluir checkpoints protegidos sem autorização.
24. Integrar o sistema de checkpoints ao Scope Guardian e ao Quality Gate Engine.
25. Definir políticas de backup conforme a criticidade e os requisitos do projeto.
26. Automatizar backups quando tecnicamente seguro e necessário.
27. Proteger código, dados, configurações, documentação e memória persistente conforme aplicável.
28. Adotar a estratégia de backup 3-2-1 quando a criticidade justificar.
29. Manter cópias independentes do ambiente principal quando necessário.
30. Proteger backups contra acessos indevidos e alterações não autorizadas.
31. Definir políticas de retenção e descarte seguro das cópias.
32. Impedir exclusão silenciosa de backups e informações protegidas.
33. Definir objetivos de recuperação RPO e RTO conforme os requisitos do projeto.
34. Manter procedimentos documentados de restauração e recuperação.
35. Testar periodicamente a recuperação de backups relevantes.
36. Validar compatibilidade entre código, banco de dados e configurações durante restaurações.
37. Verificar integridade e funcionalidades após procedimentos de recuperação.
38. Preservar informações legítimas geradas após o ponto de recuperação quando tecnicamente possível.
39. Exigir autorização antes de restaurar ambientes críticos.
40. Manter procedimentos de recuperação após falhas graves ou perda do ambiente principal.
41. Monitorar falhas de backup e condições que comprometam a recuperação.
42. Controlar consumo de armazenamento e crescimento do histórico.
43. Auditar licenças, dependências e permissões das ferramentas de backup.
44. Priorizar ferramentas gratuitas e infraestrutura disponível quando adequadas.
45. Proibir contratação de armazenamento ou serviços de recuperação pagos sem autorização.
46. Registrar evidências, limitações e resultados dos testes de recuperação.
47. Impedir declaração de backup ou recuperação validada sem evidências verificáveis.
48. Homologar o DIF Recovery Engine em projeto fictício e isolado antes da utilização real.

A aprovação documental não comprova implementação ou homologação e não autoriza despesas ou instalação de dependências.
