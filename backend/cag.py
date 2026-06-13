"""Context-Augmented Generation helpers."""


def apply_context(user_id, question, base_answer, context_items):
    """Apply saved user context to the base RAG answer."""
    if not context_items:
        return base_answer, []

    context_parts = []
    context_used = []

    for item in context_items:
        key = str(item.get("key", "")).strip()
        value = str(item.get("value", "")).strip()

        if key and value:
            context_parts.append(f"{key}: {value}")
            context_used.append(key)

    if not context_parts:
        return base_answer, []

    context_text = "; ".join(context_parts)

    augmented_answer = (
        f"{base_answer}\n\n"
        f"Contexto CAG utilizado para el usuario {user_id}: {context_text}. "
        f"Con base en este contexto, la explicación se adapta a la consulta: {question}"
    )

    return augmented_answer, context_used