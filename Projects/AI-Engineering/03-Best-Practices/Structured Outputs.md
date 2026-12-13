---
type: ai-best-practice
category: Data & Validation
maturity: learning
---

# Structured Outputs

## When to Use It
- Whenever downstream software acts on LLM output.

## Failure Mode It Prevents
- Free-text drift, missing fields, and JSON parsing crashes.

## Minimal Reusable Pattern / Snippet
```text
Add your verified implementation pattern after completing your first project with this practice.
```

## Notes & Gotchas
- **Gemini Developer API forbids `additionalProperties`:** Pydantic `dict[str, float]` fields emit JSON Schema `additionalProperties`, which `google-genai` rejects in Developer API mode. Model key-value pairs as a typed list instead (e.g., `list[CADParameter]` with explicit `name` and `value_mm` fields), and add an offline unit test that runs `t_schema` on every response model.
- **Keep server-only tokens out of LLM schemas:** Separate the LLM response model (`VLMCritiqueOutput`) from the enriched internal model (`VLMCritique` with `vlm_pass_token`) so the model is never asked to emit security/gate tokens.
