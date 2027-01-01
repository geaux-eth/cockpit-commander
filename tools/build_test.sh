# builds the playable test copy into /home/claude/deploytest from master.html (add "publish" to copy it into test/)
set -e; cd /home/claude/cockpit-commander
python3 - <<'P'
s=open('master.html').read(); k="try { S = migrateSave(JSON.parse(localStorage.getItem('cc-save-v1'))) }"; assert s.count(k)==1
a,b=s.split(k); b=(k+b).replace('cc-save-v1','cc-test-v2'); a+="try { if (localStorage.getItem('cc-test-v2') === null) localStorage.removeItem('sl-film') } catch (e) {}\n"; a+="try { if (/[?&]new\\b/.test(location.search)) { localStorage.setItem('cc-test-v2', ''); localStorage.removeItem('sl-film'); history.replaceState(null, '', location.pathname) } } catch (e) {}\n"; _="try { if (!localStorage.getItem('cc-test-v2') && localStorage.getItem('cc-save-v1')) localStorage.setItem('cc-test-v2', localStorage.getItem('cc-save-v1')) } catch (e) {}\n"
open('/home/claude/uinew/test_build.html','w').write(a+b)
P
rm -rf /home/claude/deploytest; mkdir -p /home/claude/deploytest; python3 tools/deploy_split.py /home/claude/uinew/test_build.html /home/claude/deploytest | tail -3
mkdir -p /home/claude/deploytest/worlds; cp art/desk/worlds/*.webp /home/claude/deploytest/worlds/ 2>/dev/null || true   # the photo desk's moving worlds, fetched only when picked
python3 tools/script_page.py   # the script page always says what the game says
[ -d test/circle ] && cp -r test/circle /home/claude/deploytest/   # the circling fight on its own (tools/worlds/livebuild.sh)
[ "$1" = publish ] && { rm -rf test; cp -r /home/claude/deploytest test; du -sh test; } || true
