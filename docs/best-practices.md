# Skill Security Best Practices

## 1. Start with least privilege
Enable only the tools and paths required for the task.

## 2. Use domain allowlists
Prefer exact domains (e.g., `creator.xiaohongshu.com`) over broad patterns.

## 3. Prefer read-only first
Start with read-only policies and add writes only where necessary.

## 4. Isolate runtime and output
Keep outputs in dedicated directories (e.g., `assets/`) and avoid system paths.

## 5. Explicitly gate risky actions
If shell/exec is required, document why, scope it tightly, and add review controls.

## 6. Keep examples safe by default
Templates should be secure out of the box, not merely documented as secure.

## 7. Treat lint as guardrails, not proof
A clean lint result means fewer known risks, not complete safety.
