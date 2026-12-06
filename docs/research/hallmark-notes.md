# Hallmark research notes

Status: preliminary documentation review, not a full source audit or executed evaluation.

Sources:
- https://github.com/nutlope/hallmark
- https://agentskills.io/specification

Hallmark illustrates an approach to agent-guided design quality: portable instructions, design references and a separate review/checking workflow. The Agent Skills specification supports a small entrypoint with optional supporting references, scripts and assets.

JoomCraft design decisions:
- Adopt the portable skill directory format, not Hallmark-specific implementation details.
- Keep generation instructions separate from quality check definitions and eventual execution adapters.
- Use Joomla-aware checks, installation fixtures and native content rendering rather than relying solely on visual output.
- Require versioned primary sources and reproducible evidence before publishing compatibility claims.

No upstream code or design assets were copied. No Hallmark runtime tests or complete source audit have been performed. Further investigation is needed before implementing JoomLint.
