# Git and GitHub Commands

Run these commands from inside `Student_Performance_Analysis`.

```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
git init
git status
git add .
git diff --staged
git commit -m "Initial commit: complete student analysis project"
git log --oneline

# Make README or code improvements, then:
git diff
git add .
git diff --staged
git commit -m "Improve project documentation and submission evidence"
git log --oneline

# Create the same-named empty repository on GitHub, then:
git branch -M main
git remote add origin https://github.com/<username>/Student_Performance_Analysis.git
git remote -v
git push -u origin main
git status
```

Capture screenshots of `git status`, staging, commits, `git log`, `git remote -v`,
and the successful `git push`. Invite `malaikarajpoot523@gmail.com` from the
repository Settings > Collaborators page and capture the pending invitation.
