"""Isolated settings material/language regressions; no service jobs."""
import os,sys,json
from pathlib import Path
repo=Path(__file__).resolve().parents[2]
os.environ.pop('QT_QPA_PLATFORM',None);os.environ.setdefault('QSG_RENDER_LOOP','basic')
sys.path[:0]=[str(repo/'tests/startup-deps'),str(repo/'tests')]
fixture=repo/'tests/qml_five_tabs.py';__file__=str(fixture)
exec(compile(fixture.read_text(encoding='utf-8').split("nav=named('navigation')")[0],str(fixture),'exec'))
backend._job=lambda *args:False
from PySide6.QtQml import QQmlComponent
component=QQmlComponent(engine);component.setData(b'import QtQuick; import "."; QtObject {function dutch(){I18n.language="nl"}}',QUrl.fromLocalFile(str(repo/'qml_app/check.qml')))
control=component.create();assert control,component.errors();QMetaObject.invokeMethod(control,'dutch')
theme=window.property('appearance');theme.setProperty('reducedMotion',True)
output=repo/'research/apple-polish/settings-native-captures';output.mkdir(parents=True,exist_ok=True)
checks=[]
for fancy in (False,True):
 for scheme in ('light','dark'):
  for scale in (1,1.35):
   theme.setProperty('fancy',fancy);theme.setProperty('scheme',scheme);theme.setProperty('textScale',scale)
   window.resize(760,600);window.requestActivate();QTest.qWait(100);QMetaObject.invokeMethod(popup('settingsPanel'),'open');QTest.qWait(350)
   groups=popup('settingsPanel').findChildren(QObject,'settingsGroupBackground');assert len(groups)==3
   for group in groups:assert group.property('color').alpha()==(0 if fancy else 255)
   assert popup('settingsPanel').property('title')=='Instellingen'
   path=output/(('glass' if fancy else 'smartschool')+'-'+scheme+'-'+str(scale)+'.png')
   assert window.grabWindow().save(str(path));checks.append(str(path.name));close('settingsPanel')
assert not warnings,warnings
(output.parent/'settings-verification.json').write_text(json.dumps(dict(captures=checks,warnings=warnings),indent=2),encoding='utf-8')
window.close();backend.shutdown();QTest.qWait(100);del engine;mock.stop();sandbox.cleanup();print('Settings material/language checks passed8captures')
