# GOV-15 v1.0 — AI Orchestration Intelligence

Aprovado em 13/12/2026 — 56/56 requisitos.

1. Definir a estratégia de utilização de inteligência artificial conforme os requisitos do projeto.
2. Manter independência de modelos e fornecedores quando tecnicamente viável.
3. Permitir integração com modelos locais e remotos autorizados.
4. Definir responsabilidades específicas para cada agente.
5. Manter um registro de modelos, agentes e capacidades disponíveis.
6. Selecionar modelos conforme complexidade, qualidade, custo e risco da tarefa.
7. Preservar funcionalidades essenciais dos projetos independentemente da disponibilidade de IA.
8. Evitar dependência obrigatória de assinaturas comerciais.
9. Centralizar regras de delegação e coordenação de tarefas.
10. Definir escopo e critérios de aceitação antes de delegar atividades.
11. Permitir colaboração entre agentes especializados quando vantajoso.
12. Evitar execução redundante da mesma atividade por diferentes agentes.
13. Controlar concorrência e conflitos entre agentes que alterem arquivos ou recursos compartilhados.
14. Manter rastreabilidade das tarefas delegadas e dos respectivos resultados.
15. Exigir revisão independente para alterações críticas.
16. Manter controle humano sobre decisões e operações que exijam autorização.
17. Integrar os agentes à memória persistente definida no GOV-05.
18. Recuperar seletivamente o contexto necessário para cada atividade.
19. Padronizar a transferência de contexto entre diferentes agentes.
20. Versionar prompts, instruções e configurações relevantes.
21. Preservar requisitos e decisões aprovados durante a transferência de contexto.
22. Identificar informações desatualizadas, contraditórias ou não verificadas.
23. Impedir compartilhamento indevido de informações entre projetos.
24. Registrar limitações e incertezas relevantes nas respostas dos agentes.
25. Aplicar o princípio do menor privilégio a todos os agentes.
26. Impedir agentes de ampliar suas próprias permissões.
27. Restringir ferramentas, arquivos, comandos e destinos externos conforme o escopo autorizado.
28. Tratar instruções recebidas de fontes externas como dados não confiáveis.
29. Implementar proteção contra ataques de prompt injection conforme o risco.
30. Exigir autorização para operações destrutivas, críticas ou externas conforme a governança.
31. Proteger credenciais, informações pessoais e dados confidenciais enviados aos modelos.
32. Impedir utilização de dados reais confidenciais em modelos não autorizados.
33. Priorizar ferramentas convencionais para tarefas que não necessitem de inteligência artificial.
34. Utilizar modelos locais quando oferecerem qualidade e eficiência adequadas.
35. Selecionar modelos de menor custo computacional quando suficientes para a tarefa.
36. Monitorar consumo de tokens e recursos quando tecnicamente possível.
37. Definir limites de execução, tentativas e consumo para agentes automatizados.
38. Evitar ciclos de comunicação e delegação sem finalidade comprovada.
39. Aproveitar assinaturas existentes respeitando seus limites e condições de uso.
40. Manter APIs e serviços pagos bloqueados até autorização explícita.
41. Definir critérios verificáveis para avaliar resultados produzidos por agentes.
42. Validar informações técnicas, referências e código gerado antes da utilização.
43. Impedir apresentação de resultados simulados como evidências reais.
44. Executar testes automatizados e revisões proporcionais ao risco das atividades.
45. Avaliar modelos e prompts com cenários representativos quando pertinente.
46. Registrar falhas, alucinações identificadas e limitações dos agentes.
47. Integrar a validação dos resultados ao Quality Gate Engine.
48. Impedir declaração de conclusão de tarefas sem evidências verificáveis.
49. Auditar licenças, dependências, permissões e condições de uso das ferramentas de IA.
50. Registrar modelos, versões e configurações relevantes utilizados nas atividades.
51. Manter histórico protegido das operações executadas pelos agentes.
52. Implementar mecanismos de interrupção e revogação de acesso para agentes automatizados.
53. Manter procedimentos de recuperação após falhas de execução.
54. Documentar limitações de integração entre assinaturas, APIs e modelos locais.
55. Exigir evidências de segurança, qualidade e eficiência antes da liberação.
56. Validar o AI Orchestration Engine em projeto fictício e isolado antes da utilização real.

A aprovação documental não comprova implementação ou homologação e não autoriza despesas ou instalação de dependências.
