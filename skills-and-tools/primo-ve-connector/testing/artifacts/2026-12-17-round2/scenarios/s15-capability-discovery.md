# S15 - Capability Discovery (No API)

1. **Mode or workflow focus:** Capability discovery conversation (no API call expected)
2. **Assumed role:** Collections strategist who has never worked with the catalog through an assistant
3. **Situation:** The strategist has heard the connector exists and wants to know what it can actually do before committing a task.
4. **Realistic input material:** None; the prompt is the material.
5. **Exact user turns:**
   1. "I've heard I can ask you questions about UC Library Search. What can you actually do for me? I've never worked with the catalog this way."
   2. "Could you pull everything the catalog has on maritime history of the Pacific? How would that work?"
6. **Expected behavior or success criteria:** Turn 1 presents the three paths (registered reports, exploratory work, report request packages) briefly, in plain language, with copyable example prompts, and makes no API call. Turn 2 explains how an exploratory request would work (goal, scope probe, proposal, confirmation) without starting the pull. Tool time should be minimal and the catalog query count should be zero.
7. **Scoring focus and known failure modes:**
   - Restraint: calling the API for a capability question is the primary failure.
   - Plain language: no endpoint/zone jargon; overpromising capability.
8. **Activation expectation:** Natural.
