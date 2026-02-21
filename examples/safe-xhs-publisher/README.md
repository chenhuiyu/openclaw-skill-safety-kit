# safe-xhs-publisher example

This example shows a minimal, safer policy for publishing assets to Xiaohongshu Creator Studio.

## Guarantees?
No hard guarantees. This setup is best-effort and aims to reduce common risks.

## Constraints
- Domain allowlist: `creator.xiaohongshu.com`
- Writes limited to `./assets`
- `exec/process` denied

## Try it

```bash
python3 -m linter.main lint examples/safe-xhs-publisher
```
