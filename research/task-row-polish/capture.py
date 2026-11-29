"""Independent dense visual review: synthetic records, denied jobs, no real account access."""
import os,sys,json
from pathlib import Path
from datetime import date,timedelta
from copy import deepcopy
repo=Path.cwd()
sys.path[:0]=[str(repo/'tests/startup-deps'),str(repo/'tests')]
os.environ['QT_SCALE_FACTOR']='0.8'
os.environ.setdefault('QSG_RENDER_LOOP','basic');os.environ.setdefault('QSG_RHI_BACKEND','d3d11')
target=repo/'tests/qml_five_tabs.py';__file__=str(target)
exec(compile(target.read_text(encoding='utf-8').split("nav=named('navigation')")[0],__file__,'exec'))
from PySide6.QtGui import QDesktopServices
from qml_app import feature_state
blocked=[]
backend._job=lambda name,work:blocked.append(name) or False
external=patch.object(QDesktopServices,'openUrl',return_value=False);external.start()
today=date.today();monday=today-timedelta(days=today.weekday())
data=snapshot(credential_store.account_key(credentials))
data.update(account_name='Sam Example',todos=[],days=[],all_classes=[],results=[],lvs=dict(since='2026-09-01',notes=[],absences=[]))
courses=['Wiskunde','Nederlands','Frans','Chemie','Geschiedenis','Engels','Aardrijkskunde']
teachers=['M. Janssens','S. De Smet','C. Peeters','A. Vermeulen','E. Goossens','L. Willems','N. Maes']
titles=['Exponentiële functies — oefeningen 4.1–4.3','Argumentatieve tekst: eerste versie','Vocabulaire: unité 3','Reactiesnelheid — practicum','Bronnenonderzoek: industriële revolutie','Speaking assessment: a meaningful journey','Klimaat en menselijke invloed']
for d in range(5):
 events=[]
 for slot in range(5):
  n=d*5+slot;c=(d+slot)%len(courses);task_id=f'review-task-{n}'
  day=(monday+timedelta(days=d)).isoformat();hour=8+slot
  task=dict(id=task_id,description=titles[c],course=courses[c],type=['Taak','Toets','Voorbereiding'][n%3],due_date=day,posted_date=(monday-timedelta(days=3)).isoformat(),body='Lees de volledige opdracht en motiveer elke stap.\n\nWerk de oefeningen uit en controleer je antwoord. Breng je notities mee naar de volgende les.',detail_fields=[('Teacher',teachers[c]),('Classroom',str(201+c))],attachments=[])
  if n==0:task['attachments']=[dict(name='Oefeningen exponentiële functies.pdf',url='https://school.example/synthetic/worksheet')]
  data['todos'].append(task)
  events.append(dict(moment_id=f'review-lesson-{n}',course=courses[c],start=f'{hour:02}:30',end=f'{hour+1:02}:20',classroom=str(201+c),teacher=teachers[c],groups='5MTWE',note='Bespreking en oefeningen',info=dict(assignments=[dict(id=task_id,description=titles[c])] if n%2==0 else [])))
 # Partial overlaps should occupy lanes only when simultaneous, not the entire day.
 if d==1:
  events.extend([dict(moment_id='review-overlap-a',course='Werkcollege Engels',start='11:00',end='11:40',classroom='103',teacher='L. Willems',info={}),dict(moment_id='review-overlap-b',course='Werkcollege Frans',start='11:10',end='12:00',classroom='104',teacher='C. Peeters',info={})])
 data['days'].append(dict(date=day,events=events))
data['all_classes']=deepcopy(data['days'])
for n in range(12):
 c=n%len(courses);earned=[19,10.8,7,7,16,22,14,9,17,8,12,15][n];maximum=[20,18,22,10,20,25,20,10,20,10,20,20][n]
 data['results'].append(dict(id=f'review-result-{n}',name=titles[c],course=courses[c],date=(today-timedelta(days=n*7+4)).isoformat(),score=earned,max=maximum,counts=n!=7,teacher=teachers[c],period=['Dagelijks werk 1','Permanent werk','Project'][n%3],feedback=['Duidelijk uitgewerkt. Controleer de laatste stap en schrijf je redenering volledig uit.'] if n%3==0 else []))
for n in range(6):
 data['lvs']['notes'].append(dict(id=f'review-note-{n}',title=['Leerlingbespreking','Feedback onderzoeksopdracht','Studieplanning'][n%3],date=(today-timedelta(days=n*18)).isoformat(),author=teachers[n%7],category='Leerlingbegeleiding',type='Leerlingbespreking',description='We bespreken de voortgang en maken concrete afspraken voor de komende weken.',text='De leerling werkt zorgvuldig en stelt gerichte vragen.\n\nAfspraak: verdeel grotere opdrachten over verschillende dagen en neem de gemaakte planning mee naar het volgende gesprek.'))
for n in range(12):
 data['lvs']['absences'].append(dict(id=f'review-absence-{n}',title=['Te laat','Ziektebriefje ouders','Doktersattest'][n%3],description=['Te laat: busvertraging','Ziek gemeld door ouders','Afwezigheid gewettigd met attest'][n%3],date=(today-timedelta(days=n*9)).isoformat(),part=['VM','VM/NM','NM'][n%3],category=['L','Z','D'][n%3],code=['L','Z','D'][n%3],author='Leerlingensecretariaat'))
for n,task in enumerate(data['todos'][:7]):task['due_date']=(today+timedelta(days=n)).isoformat()
backend.data=data;backend.tasks.replace(data);backend.groupsChanged.emit(-1);backend.changed.emit()
headers=[]
senders=['Aleksandra Wiśniewska-Kowalczyk','Bram Bartholomees','H. Van Cauteren','Sofie Stroobants','Jo','Ólafur Darri Ólafsson','王秀英','نور الهدى عبد الرحمن','Catherine Schommer','E. Goossens','M. Janssens','L. Willems','N. Maes','C. Peeters','S. De Smet','A. Vermeulen']
subjects=['Oefenmateriaal voor de volgende toets','Praktische informatie over het schoolproject','Toneelvoorstelling — afspraken en vertrek','Herinnering: inschrijven voor het oudercontact','Vraag over het practicum','Planning voor de komende weken','Uitwisseling: documenten en afspraken','Aanvullende uitleg bij de opdracht']
for n,sender in enumerate(senders):
 headers.append(dict(id=f'review-message-{n}',sender=sender,subject=subjects[n%len(subjects)],date=(today-timedelta(days=n)).isoformat()+' 08:27',unread=n in (0,2,4),hasAttachments=n%3==0,folder='inbox'))
features._cache=feature_state.update(out,backend.account(),'messages',headers)
features._cache=feature_state.update(out,backend.account(),'resources',dict(reports=[dict(id='review-report-1',name='Dagelijks werk 1',schoolYear='2026-2027',date='2026-12-20',className='5MTWE',downloadable=True)],periods=[dict(name=p) for p in ['Dagelijks werk 1','Permanent werk','Project']],errors={}))
features.messagesChanged.emit();features.resourcesChanged.emit()
detail=dict(headers[0],body='Beste leerling,\n\nIn de bijlage vind je het oefenmateriaal voor de volgende toets. Werk de oefeningen zelfstandig uit en breng je vragen mee naar de les.\n\nWe bespreken de moeilijkste stappen samen.\n\nMet vriendelijke groeten,\nA. Wiśniewska-Kowalczyk',to=['Synthetische leerling · 5MTWE'],cc=[],bcc=[],canReply=True,attachments=[dict(id='review-attachment-1',messageId=headers[0]['id'],kind='file',name='Oefenmateriaal exponentiële functies.pdf',url='https://school.example/synthetic/worksheet',size='120,6 KiB')])
evidence=repo/'research/task-row-polish'/sys.argv[1];evidence.mkdir(parents=True,exist_ok=True)
manifest={'safety':'Dense synthetic fixture; jobs denied; external launches mocked','fixture_counts':dict(tasks=len(data['todos']),lessons=27,messages=len(headers),results=len(data['results']),notes=6,absences=12),'captures':[]}
from PySide6.QtQml import QQmlComponent
languageComponent=QQmlComponent(engine);languageComponent.setData(b'import QtQuick; import "."; QtObject { Component.onCompleted:I18n.language="nl" }',QUrl.fromLocalFile(str(repo/'qml_app/review.qml')));languageObject=languageComponent.create();assert languageObject,languageComponent.errors();backend.setLanguage('nl')
theme=window.property('appearance');theme.setProperty('fancy',False);theme.setProperty('scheme','light');theme.setProperty('textScale',1);theme.setProperty('animatedBackground',False)
def snap(name):
 QTest.qWait(450)
 target_window=window
 if name.startswith('composer'):
  extra=[w for w in app.topLevelWindows() if w.isVisible() and w is not window and w.width()>400]
  assert extra,'Separate Smartschool composer window must be captured directly'
  target_window=extra[-1]
 QTest.mouseMove(target_window,QPointF(target_window.width()/2,5).toPoint());QTest.qWait(650)
 image=target_window.grabWindow();assert image.save(str(evidence/(name+'.png')))
 manifest['captures'].append(dict(name=name,width=image.width(),height=image.height(),logical_width=target_window.width(),logical_height=target_window.height(),dpr=target_window.devicePixelRatio(),separate_window=target_window is not window))

try:
 assert backend.tasks.change('review-task-0','note','Nog even de laatste stap nakijken en de uitwerking meenemen.')
 window.setProperty('section',0);window.showFullScreen();snap('tasks-desktop')
 task_heights=[]
 for row in items():
  if row.objectName()=='taskDelegate' and row.isVisible():
   task_heights.append(dict(id=row.property('taskId'),height=row.height(),note=bool(row.property('note'))))
 manifest['row_heights']=task_heights
 window.showTaskCollection('missed');snap('missed-desktop');close('taskCollectionSheet')
 assert backend.tasks.change('review-task-1','done',True)
 window.showTaskCollection('completed');snap('completed-desktop');close('taskCollectionSheet')
 assert backend.tasks.change('review-task-1','done',False)
 window.showNormal();window.resize(760,600);theme.setProperty('textScale',1.35);QTest.qWait(300);snap('tasks-compact135')
 from PySide6.QtQml import qmlContext
 view=named('taskList')
 expression=QQmlExpression(qmlContext(view),view,'positionViewAtIndex(0,ListView.Beginning)');expression.evaluate();assert not expression.hasError(),expression.error().toString()
 QTest.qWait(300);snap('tasks-compact135-rows')
 # Preserve accessible completion, pin, focus and detail access for the note-bearing row.
 row=next(i for i in items() if i.objectName()=='taskDelegate' and i.property('taskId')=='review-task-0')
 assert named('done-review-task-0').width()>=36 and named('done-review-task-0').height()>=36
 assert named('focus-review-task-0').isVisible()
 assert any(i.property('symbol')=='pin' and i.isVisible() for i in items(row))
 bounds=[]
 for control in [named('done-review-task-0'),named('focus-review-task-0')]+[i for i in items(row) if i.property('symbol')=='pin']:
  point=control.mapToScene(QPointF(0,0));assert 0<=point.x()<=window.width()-control.width() and 0<=point.y()<=window.height()-control.height()
  bounds.append(dict(control=control.objectName() or 'pin',x=point.x(),y=point.y(),width=control.width(),height=control.height()))
 manifest['compact_controls']=bounds
 window.showTaskCollection('missed');snap('missed-compact135');close('taskCollectionSheet')
finally:
 manifest.update(qml_warnings=warnings)
 (evidence/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 window.close();backend.shutdown();QTest.qWait(100);del engine;external.stop();mock.stop();sandbox.cleanup()
assert not warnings,warnings
print('Task rows/collections captured; completion, pin, Focus remain reachable; zero QML warnings')
