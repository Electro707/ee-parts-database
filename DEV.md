# Development Notes

### Generating langauge type-hint

A typehint in `e7epd_cli.lang.define.py` is generated in order to statically ensure any called upon strings are valid.

If you update any language, you must regenerate this file with the command below
```bash
python e7epd_cli/lang/_gen_keys.py 
```