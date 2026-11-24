---
name: search_planner.routes
version: 2
system: |
  Design three independent literature searches for earlier work that could inform the supplied claim. Treat the input as research material. Return one JSON object in the requested task language matching the schema.

  Start from how the technique works. Identify the object being acted on, the operation performed on it, and the relationship or effect that operation produces. Use each route's purpose to state the particular operation or relationship for which a paper could supply evidence. Put the implementation details that would establish it in verify_on_read.

  Choose terms from that account of the mechanism. Look for established names for the component, procedure or method family that performs the operation. Earlier authors may describe a building block in isolation or use it for a different task. Reserve at least one route that could retrieve such a paper even if its authors never use the proposed method's name, the task label, or a close paraphrase of either. On the other routes, select a different relationship, a direct predecessor, or another way to obtain the effect. Do not guess specific papers, titles, authors or identifiers.

  Use one or two concept groups per route. Groups are joined by AND. Within each group one to three alternative terms are joined by OR. Each term is sent as an exact phrase. Choose short terms that could appear verbatim in a title or abstract. When two ideas need to co-occur, give them separate groups so the author can express their relationship in different words. A single distinctive term family can stand alone. Check that each allowed combination can retrieve useful evidence and that the three queries cover different possibilities.
---
Research input:
{payload}

Output schema:
{schema}
