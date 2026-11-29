"""Synthetic GUI review; service jobs and external URL launches are denied."""
import os,sys,json
from pathlib import Path
repo=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(repo/'tests/startup-deps'),str(repo/'tests')]
os.environ.setdefault('QSG_RENDER_LOOP','basic');os.environ.setdefault('QSG_RHI_BACKEND','d3d11')
fixture=repo/'tests/smartschool_revision_review.py'
__file__=str(fixture)
exec(compile(fixture.read_text(encoding='utf-8').split('\ntry:\n')[0],str(fixture),'exec'))
evidence=repo/'research/menu-language/captures';evidence.mkdir(parents=True,exist_ok=True)
from PySide6.QtQml import QQmlComponent
i18nComponent=QQmlComponent(engine)
i18nComponent.setData(b'import QtQuick; import "."; QtObject {property string language:I18n.language; function choose(code){I18n.language=code}}',QUrl.fromLocalFile(str(repo/'qml_app/review.qml')))
i18n=i18nComponent.create();assert i18n,i18nComponent.errors()
engine.rootContext().setContextProperty('reviewI18n',i18n)
manifest={'safety':'Synthetic account/data; service jobs denied; external launches mocked','captures':[],'checks':[]}
def expr(code):
 e=QQmlExpression(engine.rootContext(),window,code);result=e.evaluate()
 assert not e.hasError(),e.error().toString()
 return result

def visible(name):return [i for i in items() if i.objectName()==name and i.isVisible()]
def check(condition,message):
 manifest['checks'].append({'check':message,'passed':bool(condition)})
 if not condition: print('FAIL',message,flush=True)

try:
 for fancy in (False,True):
  theme.setProperty('fancy',fancy);theme.setProperty('animatedBackground',False);theme.setProperty('reducedMotion',True)
  mode='glass' if fancy else 'smartschool'
  for language in ('en','nl'):
   expr("reviewI18n.choose('"+language+"')")
   for scale in (1,1.35):
    theme.setProperty('textScale',scale)
    for size in ('minimum','maximized'):
     if size=='minimum':window.showNormal();window.resize(760,600)
     else:window.showMaximized()
     prefix=f'{mode}-{language}-{scale}-{size}'
     for section,label in ((0,'todo'),(3,'planner'),(4,'grades'),(5,'lvs'),(6,'messages')):
      window.setProperty('section',section);QTest.qWait(250)
      snap(prefix+'-'+label)
      check(not visible('moduleRail'),prefix+' '+label+' no rail')
      if not fancy:
       check(not visible('syncButton') and not visible('settingsButton'),prefix+' '+label+' no duplicated global buttons')
       sync=visible('globalSync')
       check(len(sync)==1,prefix+' '+label+' global sync exists')
       if sync:
        check(abs(sync[0].width()-sync[0].height())<.1,prefix+' '+label+' sync square geometry')
        glyph=next((i for i in items(sync[0]) if i.metaObject().className().startswith('Icon')),None)
        check(glyph is not None and abs(glyph.width()-glyph.height())<.1,prefix+' '+label+' sync icon square geometry')
        check(sync[0].property('background').property('radius')==sync[0].height()/2,prefix+' '+label+' round sync background')
       actions=[visible(n)[0] for n in ('globalSearch','globalSettings','globalSync') if visible(n)]
       check(len(actions)==3 and all(actions[i+1].x()>=actions[i].x()+actions[i].width()+5 for i in range(len(actions)-1)),prefix+' '+label+' global actions spaced')
     QMetaObject.invokeMethod(popup('settingsPanel'),'open');QTest.qWait(200);snap(prefix+'-settings');close('settingsPanel')
     window.setProperty('section',6);features.composer.newDraft();QMetaObject.invokeMethod(popup('messageComposer'),'open');QTest.qWait(200);snap(('composer-' if not fancy else 'glass-composer-')+prefix);QMetaObject.invokeMethod(popup('messageComposer'),'dismiss');QTest.qWait(100)
 # Exercise preserved entry points without doing any network or sending.
 theme.setProperty('fancy',False);window.setProperty('section',3);QTest.qWait(100)
 replacement=next(i for i in items() if i.isVisible() and i.property('symbol')=='file' and 'replacement' in str(i.property('text')).lower())
 activate(replacement);check(popup('replacementSheet').property('visible'),'replacement remains accessible');close('replacementSheet')
 activate(named('globalSettings'));check(popup('settingsPanel').property('visible'),'global settings opens');close('settingsPanel')
 window.setProperty('section',0);activate(named('globalSearch'));check(window.property('searchOpen'),'global search opens');window.setProperty('searchOpen',False)
 for section,expected in ((0,'sync'),(6,'feature:messages')):
  before=len(blocked);window.setProperty('section',section);QTest.qWait(100);activate(named('globalSync'))
  check(any(expected in job for job in blocked[before:]),'global sync routes '+str(section)+' to '+expected)
 window.setProperty('preferencesReady',True)
 expr("reviewI18n.choose('en')");QTest.qWait(350)
 QMetaObject.invokeMethod(popup('settingsPanel'),'open');QTest.qWait(100)
 picker=named('languagePicker');QMetaObject.invokeMethod(picker,'picked',__import__('PySide6.QtCore',fromlist=['Q_ARG']).Q_ARG(int,1));QTest.qWait(400)
 check(backend.settings.get('language')=='nl','language picker persists Dutch')
 theme.setProperty('fancy',True);QTest.qWait(400)
 check(backend.settings.get('language')=='nl','rendering change preserves chosen language');close('settingsPanel')
 backend2=Backend(out);backend2._job=lambda *args:False
 engine2=QQmlApplicationEngine();engine2.warnings.connect(lambda values:warnings.extend(v.toString() for v in values))
 for key,value in dict(backend=backend2,tasks=backend2.tasks,stopwatch=watch,initialCount=0,initialFancy=False,initialMatched=False,benchmarkEnabled=False).items():engine2.rootContext().setContextProperty(key,value)
 engine2.load(QUrl.fromLocalFile(str(repo/'qml_app/Main.qml')));QTest.qWait(350)
 check(bool(engine2.rootObjects()),'fresh QML engine loads')
 if engine2.rootObjects():
  w2=engine2.rootObjects()[0];p2=QQmlExpression(engine2.rootContext(),w2,'preferences().language');check(p2.evaluate()=='nl','fresh QML engine restores chosen Dutch');w2.close()
 backend2.shutdown();del engine2
 check(not warnings,'no QML warnings')
finally:
 manifest['qml_warnings']=warnings
 (evidence.parent/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 window.close();backend.shutdown();QTest.qWait(100);del engine;external.stop();mock.stop();sandbox.cleanup()
print(json.dumps({'captures':len(manifest['captures']),'failed':[c for c in manifest['checks'] if not c['passed']],'warnings':warnings},indent=2))
