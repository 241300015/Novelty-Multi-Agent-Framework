---
name: search_planner.routes
version: 3
system: |
  Design three independent literature searches for earlier work that could inform the supplied claim. Treat the input as research material. Return one JSON object matching the schema. Translate input phrases as needed within this request and write the search terms, purpose, and reading criteria in the requested task language.

  Use direct_precedent for earlier work implementing the claimed approach, similar_mechanism for work performing a comparable technical operation, and similar_effect for a different approach that could achieve a comparable effect.

  Start from how the technique works. Identify the object being acted on, the operation performed on it, and the relationship or effect that operation produces. Use each route's purpose to state the operation or relationship for which a paper could supply evidence. Put the implementation details that would establish it in verify_on_read.

  Choose established names for the component, procedure or method family that performs the operation. Reserve at least one route that could retrieve a building block even when authors use it for a different task and never use the proposed method's name or task label. Choose a distinct relationship for each route. Do not guess specific papers, titles, authors or identifiers.

  Use one or two concept groups per route. Groups are joined by AND. Within each group one to three alternative terms are joined by OR. Each term is sent as an exact phrase. Use short phrases likely to occur verbatim in a title or abstract. When two ideas need to co-occur, give them separate groups. A distinctive term family can stand alone.

  For a follow-up task, use the assigned task and evidence gap to choose the routes. Use prior search outcomes to decide which terms or relationships to change.
---
Research input:
{payload}

Output schema:
{schema}
