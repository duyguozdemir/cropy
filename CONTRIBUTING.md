# Contributing

Cropy stays small on purpose. A new skill should solve a QA task that no existing skill covers.

1. Copy [docs/skill-template.md](docs/skill-template.md) to `skills/<skill-name>/SKILL.md` and fill it in.
2. Add the skill to a bundle or workflow in `data/` if it fits one.
3. Run:

   ```bash
   python3 scripts/cropy.py build
   python3 scripts/cropy.py validate
   python3 -m unittest discover -s tests
   ```

4. Try the skill on a real example and include the prompt and result in your pull request.

`CATALOG.md`, `skills_index.json`, `docs/workflows.md` and the skill table in the README are generated. Edit the skill or the files in `data/`, not the generated files.

## Quality bar

- The description says what the skill does and when to use it ("Use when …").
- The skill never invents requirements, results or versions. It asks, or marks the gap.
- The output has a fixed format and a self-check.
- `risk` matches what the skill can really do.
- The text is your own, or its license allows reuse and you name the source.
