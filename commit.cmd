cd /d C:\Users\User\f1000-p19\allmeta
git worktree remove --force C:\Users\User\f1000-p19\allmeta-orig
git config user.name "Mahmood Ahmad"
git config user.email "mahmood726@gmail.com"
git add component-nma/index.html component-nma/README.md hub/shared/tests/component-nma-parity.spec.mjs component-nma/tests/fixtures/cnma-validation-oracle.json
git status --short
git -c core.hooksPath=.githooks commit -q -F C:\Users\User\f1000-p19\jobs\commitmsg.txt
echo COMMIT_EXIT=%ERRORLEVEL%
git log -1 --format="%H %an <%ae> %ad %cd" --date=raw
git rev-parse HEAD:component-nma/index.html HEAD^{tree}
git show --stat HEAD
git fetch -q origin
git rev-parse origin/main
git status --short
