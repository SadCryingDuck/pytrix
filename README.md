# pytrix
A matrix homeserver focused on the client server API, using the v1.19 spec. Purely for learning purposes.

## Requirements
- [uv](https://docs.astral.sh/uv/) - installs python and dependencies
- [prek](https://github.com/j178/prek) - git hooks to help with checks

## Running pytrix during development
```bash
uv run granian --interface asgi --factory pytrix.app:create_app --reload
```

## Checks
```bash
prek run --all-files
```
Before you run the command above for the first time, run the following command from the base project directory
```bash
prek install
```
