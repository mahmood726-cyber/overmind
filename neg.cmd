cd /d C:\Users\User\f1000-p19\allmeta
if not exist C:\Users\User\f1000-p19\allmeta-orig git worktree add --detach C:\Users\User\f1000-p19\allmeta-orig origin/main
cd /d C:\Users\User\f1000-p19\allmeta-orig
git log -1 --format=%H
copy /y C:\Users\User\f1000-p19\allmeta\component-nma\tests\fixtures\cnma-validation-oracle.json component-nma\tests\fixtures\
cd hub\shared\tests
copy /y C:\Users\User\f1000-p19\jobs\component-nma-parity.spec.mjs component-nma-parity.spec.mjs
copy /y C:\Users\User\f1000-p19\jobs\pw.strict.config.mjs zz-p19-local.config.mjs
if not exist node_modules call npm ci --no-audit --no-fund
set PW_CHANNEL=msedge
call npx playwright test component-nma-parity.spec.mjs --config zz-p19-local.config.mjs --workers=1 --reporter=line
echo PW_ORIGINAL_PAGE_EXIT=%ERRORLEVEL%
