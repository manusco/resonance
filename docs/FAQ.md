# ❓ Frequently Asked Questions (FAQ)

## 🎯 Onboarding

### Can I start with a task?
Yes. For example, “Use our approved pricing page to correct this proposal.” Share the page or grant access if needed. The specialist can use your existing sources directly.

### When should I use `/init`?
Use it if you want project notes and templates in your repository. You can use the skills without setting these up.

## 🛠️ Usage

### What if I already have project notes?
Keep them where they are. Preserve files that contain your decisions or are referenced by your tools.

### How do I update the rules?
Edit the project instructions your agent uses. If you keep project principles in `.resonance/00_soul.md`, update them there.

### I ran `forge.py commands` and the shims landed in the wrong folder?
The Forge writes shims relative to the PARENT of the `.forge/` directory, not your current working directory. Put `.forge/` at the project root and the shims land at the root, wherever you run the command from.

### Can I run a system check manually?
Yes. You can verify your skills, workflows, and memory structure without invoking an LLM.

**Mac / Linux**:
```bash
chmod +x ./resonance.sh
./resonance.sh
```

**Windows (PowerShell)**:
```powershell
.\resonance.ps1
```

### I have my own way of doing things. Can I change the workflows?
Yes. Workflows in `.agent/workflows/` are just markdown files. Edit them to fit your team's style. Resonance is descriptive, not prescriptive.
