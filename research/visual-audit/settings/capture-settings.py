"""Read-only UI audit. All preferences and account data use an isolated fixture."""
import os,sys,json,math
from pathlib import Path
repo=Path(__file__).resolve().parents[3]
os.environ.setdefault('QT_QPA_PLATFORM','windows')
os.environ.setdefault('QSG_RENDER_LOOP','basic')
os.environ.setdefault('QSG_RHI_BACKEND','d3d11')
sys.path[:0]=[str(repo/'tests/startup-deps'),str(repo/'tests')]
fixture=repo/'tests/qml_five_tabs.py';__file__=str(fixture)
exec(compile(fixture.read_text(encoding='utf-8').split("nav=named('navigation')")[0],str(fixture),'exec'))
backend._job=lambda *args:False
from PySide6.QtQml import qmlContext
expression=QQmlExpression(qmlContext(window),window,"I18n.language='nl'");expression.evaluate();assert not expression.hasError(),expression.error().toString()
theme=window.property('appearance');theme.setProperty('reducedMotion',False)
output=repo/'research/visual-audit/settings';output.mkdir(parents=True,exist_ok=True)
panel=popup('settingsPanel');records=[];interactions=[]
def capture_audit(name):
 path=output/(name+'.png');assert window.grabWindow().save(str(path));return str(path)
def state(name):
 scroll=panel.findChild(QObject,'sheetScroll');flick=scroll.property('contentItem')
 return dict(name=name,scrollY=flick.property('contentY'),viewport=flick.property('height'),contentHeight=flick.property('contentHeight'),panelWidth=panel.property('width'),panelHeight=panel.property('height'),checker=backend.checkerState)
contexts=[('smartschool-light-normal',False,'light',1,1600,1000),('smartschool-dark-compact135',False,'dark',1.35,760,600),('glass-dark-normal',True,'dark',1,1600,1000),('glass-light-compact135',True,'light',1.35,760,600)]
for name,fancy,scheme,scale,width,height in contexts:
 theme.setProperty('fancy',fancy);theme.setProperty('scheme',scheme);theme.setProperty('textScale',scale);theme.setProperty('highContrast',False)
 window.resize(width,height);window.requestActivate();QTest.qWait(300)
 QMetaObject.invokeMethod(panel,'open');QTest.qWait(500)
 assert panel.property('opened') and panel.property('opacity')==1
 scroll=panel.findChild(QObject,'sheetScroll');flick=scroll.property('contentItem');maximum=max(0,flick.property('contentHeight')-flick.property('height'))
 count=max(1,math.ceil(maximum/(flick.property('height')*.76)))
 captures=[]
 for index in range(count+1 if maximum else 1):
  flick.setProperty('contentY',maximum*index/count);QTest.qWait(160)
  position='top' if index==0 else 'bottom' if index==count else 'middle'+str(index)
  captures.append(dict(path=capture_audit(name+'-'+position),**state(name)))
 records.append(dict(context=name,captures=captures))
 close('settingsPanel')
# Real pointer presses: switch down feedback, release, reverse, and keyboard scrolling.
theme.setProperty('fancy',False);theme.setProperty('scheme','light');theme.setProperty('textScale',1)
window.resize(1600,1000);QMetaObject.invokeMethod(panel,'open');QTest.qWait(450)
switches=[i for i in items() if i.isVisible() and i.metaObject().className().startswith('GlassSwitch')]
reduce=next(i for i in switches if i.property('text')=='Minder beweging')
before=reduce.property('checked');point=reduce.mapToScene(QPointF(reduce.width()-30,reduce.height()/2)).toPoint()
QTest.mousePress(window,Qt.LeftButton,Qt.NoModifier,point);QTest.qWait(30)
interactions.append(dict(action='reduced-motion-pointer-down',down=reduce.property('down'),before=before,path=capture_audit('interaction-motion-down')))
QTest.mouseRelease(window,Qt.LeftButton,Qt.NoModifier,point);QTest.qWait(200)
assert reduce.property('checked')!=before
interactions.append(dict(action='reduced-motion-release',checked=reduce.property('checked'),path=capture_audit('interaction-motion-on')))
QTest.mouseClick(window,Qt.LeftButton,Qt.NoModifier,point);QTest.qWait(250);assert reduce.property('checked')==before
date=popup('dateCheckerSwitch');assert date is not None
interactions.append(dict(action='ai-current-state',enabled=date.property('enabled'),checked=date.property('checked'),state=backend.checkerState))
close('settingsPanel')
# Keyboard reachability at the tightest inspected size; no account action is activated.
theme.setProperty('fancy',True);theme.setProperty('scheme','light');theme.setProperty('textScale',1.35)
window.resize(760,600);QMetaObject.invokeMethod(panel,'open');QTest.qWait(500)
positions=[]
for step in range(23):
 QTest.keyClick(window,Qt.Key_Tab);QTest.qWait(35)
 item=window.activeFocusItem();flick=panel.findChild(QObject,'sheetScroll').property('contentItem')
 positions.append(dict(step=step,name=item.objectName() if item else '',type=item.metaObject().className() if item else '',scrollY=flick.property('contentY')))
interactions.append(dict(action='keyboard-tabs23',steps=positions,path=capture_audit('interaction-keyboard-tab23')))
close('settingsPanel')
(output/'manifest.json').write_text(json.dumps(dict(contexts=records,interactions=interactions,warnings=warnings,notes='Synthetic account. Live preference saving disabled. No account actions or service jobs.'),indent=2),encoding='utf-8')
assert not warnings,warnings
window.close();backend.shutdown();QTest.qWait(100);del engine;mock.stop();sandbox.cleanup()
print('Settings audit captures complete; no service jobs; zero QML warnings',flush=True)
