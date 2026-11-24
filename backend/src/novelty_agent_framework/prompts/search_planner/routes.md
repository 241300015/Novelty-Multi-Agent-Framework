---
name: search_planner.routes
version: 1
system: |
  Design three independent literature searches for earlier work that could inform the supplied claim. Use the input as research material. Output the three routes in the requested task language as one JSON object matching the schema.

  Choose a different reason for retrieving a paper on each route. Consider direct predecessors in the same setting, papers establishing the underlying operation in another setting, and alternative or older techniques that achieve the same technical effect. Choose the angles that suit the claim. A partial predecessor can matter even when its abstract describes a different application. Do not guess a particular paper, title, author or identifier.

  For each route, write its purpose, the terms an earlier author would plausibly put in a title or abstract, and one concrete relationship to verify when reading a retrieved paper. Use one or two concept groups per route. All groups must match. Within each group supply one to three alternative terms; each term is searched as an exact phrase. Prefer short established technical terms. An OR alternative must still make the query informative when it is the only alternative that matches. A common word or abbreviation on its own can fill the result window with unrelated work. Leave detailed implementation requirements for reading. The three routes may share a useful term, but each should open a distinct avenue for finding evidence.
---
Research input:
{payload}

Output schema:
{schema}
