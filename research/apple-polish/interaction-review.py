"""Synthetic native interaction checks; service jobs denied."""
import os,sys,json
from pathlib import Path
repo=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(repo/'tests/startup-deps'),str(repo/'tests')]
fixture=repo/'tests/qml_five_tabs.py';__file__=str(fixture)
exec(compile(fixture.read_text(encoding='utf-8').split("nav=named('navigation')")[0],str(fixture),'exec'))
backend._job=lambda *a:False
theme=window.property('appearance');theme.setProperty('fancy',False);theme.setProperty('reducedMotion',False)
evidence=repo/'research/apple-polish/interactions';evidence.mkdir(exist_ok=True)
window.showMaximized();QTest.qWait(250)
# Use pointer input: invoking clicked would miss an overlay intercepting real input.
def click(button):
 point=button.mapToScene(QPointF(button.width()/2,button.height()/2)).toPoint()
 QTest.mousePress(window,Qt.LeftButton,Qt.NoModifier,point);QTest.qWait(30)
 assert button.property('down'),'Pointer intercepted before '+button.objectName()
 QTest.mouseRelease(window,Qt.LeftButton,Qt.NoModifier,point);QTest.qWait(250)
click(named('globalSettings'));assert popup('settingsPanel').property('visible');close('settingsPanel')
click(named('globalSearch'));assert window.property('searchOpen');window.setProperty('searchOpen',False)
window.setProperty('section',0);QTest.qWait(100)
picker=named('typeFilter');menu=picker.findChild(QObject,'glassMenu');engine.rootContext().setContextProperty('testedPicker',picker)
def js(code):
 e=QQmlExpression(engine.rootContext(),window,code);value=e.evaluate();assert not e.hasError(),e.error().toString();return value[0] if isinstance(value,tuple) else value
js('testedPicker.pointerMotion=true;testedPicker.popup.open()');QTest.qWait(65)
r=float(menu.property('reveal'));assert 0<r<1,r
assert menu.property('y')==0
assert picker.property('background').property('opacity')>0
assert window.grabWindow().save(str(evidence/'dropdown-expanding.png'))
QTest.qWait(250);assert menu.property('reveal')==1
QMetaObject.invokeMethod(menu,'close');QTest.qWait(250)
js('testedPicker.pointerMotion=false;testedPicker.popup.open()');QTest.qWait(30);assert menu.property('reveal')==1
QMetaObject.invokeMethod(menu,'close');QTest.qWait(100)
for scale in (1,1.35):
 theme.setProperty('textScale',scale);window.showNormal();window.resize(760,600);window.setProperty('section',3);QTest.qWait(250)
 dots=named('smartschoolGlobalBar');assert dots.height()>=56*scale-1
 actions=[named(n) for n in ('globalSearch','globalSettings','globalSync')]
 limit=min(i.mapToScene(QPointF(0,0)).x() for i in items() if i.isVisible() and i.objectName()=='windowDot')
 assert max(i.mapToScene(QPointF(0,0)).x()+i.width() for i in actions)<=limit-2
 assert window.grabWindow().save(str(evidence/('compact-'+str(scale)+'.png')))
assert not warnings,warnings
(evidence/'checks.json').write_text(json.dumps({'pointer_settings_search':True,'source_preserved_during_dropdown':True,'keyboard_immediate':True,'normal_and135_compact':True,'qml_warnings':warnings},indent=2))
window.close();backend.shutdown();QTest.qWait(100);del engine;mock.stop();sandbox.cleanup()
print('Pointer, dropdown continuity, keyboard and compact header checks passed')
