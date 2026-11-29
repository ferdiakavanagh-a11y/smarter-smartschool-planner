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
evidence=repo/'research/selected-ui-changes/current';evidence.mkdir(parents=True,exist_ok=True)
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
 window.showFullScreen()
 for section,label in ((0,'todo'),(3,'planner'),(4,'results'),(5,'lvs'),(6,'messages')):
  window.setProperty('section',section);snap(label+'-populated')
 # Supply the same backend reader response boundary as an actual successful request.
 window.setProperty('section',6)
 from PySide6.QtCore import QTimer
 def reader_job(name,work):
  if name!='feature:message':blocked.append(name);return False
  backend._jobs.add(name)
  result=dict(account=backend.account(),generation=features._generation,value=detail)
  QTimer.singleShot(30,lambda:backend._receive(name,result,None));return True
 backend._job=reader_job
 features._detail=detail;features.changed.emit();QTest.qWait(250)
 # Reader open is deliberately handled by the production action after selecting the row.
 row=next((i for i in items(named('messageList')) if i.property('text')==headers[0]['subject']),None)
 if row:activate(row)
 snap('message-selected')
 if popup('messageReader') and popup('messageReader').property('visible'):close('messageReader')
 window.setProperty('section',3);window.showTask('review-task-0',titles[0],'');snap('task-details');close('noteDialog')
 window.setProperty('section',5);QTest.qWait(200);workspace=named('resultsLvsWorkspace');workspace.setProperty('category','absences');snap('lvs-absences');workspace.setProperty('category','notes')
 window.setProperty('section',4);QTest.qWait(200);workspace=named('resultsLvsWorkspace');activate(named('resultsPeriodFilter'));snap('results-period-filter')
 for obj in workspace.findChildren(QObject):
  if 'Popup' in obj.metaObject().className() and obj.property('visible'):QMetaObject.invokeMethod(obj,'close')
 QTest.qWait(150)
 workspace.setProperty('reports',True);snap('reports');workspace.setProperty('reports',False)
 QMetaObject.invokeMethod(popup('settingsPanel'),'open');snap('settings');close('settingsPanel')
 window.setProperty('section',6);assert features.composer.newDraft();QMetaObject.invokeMethod(popup('messageComposer'),'open');QTest.qWait(200)
 subject=popup('messageComposer').findChild(QObject,'composeSubject');body=popup('messageComposer').findChild(QObject,'composeBody')
 assert subject and body
 subject.setProperty('text','Vraag over de oefening');body.setProperty('text','<p>Beste leerkracht,</p><p>Kunt u de laatste stap van de oefening toelichten?</p><p>Met vriendelijke groeten,<br>Synthetische leerling</p>')
 snap('composer')
 currentComposer=popup('messageComposer')
 option=currentComposer.findChild(QObject,'scheduleMessageOption');assert option
 QMetaObject.invokeMethod(option,'triggered');QTest.qWait(150)
 dialog=currentComposer.findChild(QObject,'scheduleMessageDialog');assert dialog.property('visible')
 snap('composer-schedule')
 QMetaObject.invokeMethod(dialog,'close');QTest.qWait(100)

 # Exercise the actual toolbar selection path and durable reopen, without any send.
 composer=popup('messageComposer');QMetaObject.invokeMethod(body,'selectAll')
 bold=next(obj for obj in composer.findChildren(QObject) if obj.property('command')=='bold')
 QMetaObject.invokeMethod(bold,'clicked');QTest.qWait(100);QMetaObject.invokeMethod(composer,'saveContent')
 assert features.composer.saveDraft()
 draft=next(d for d in features.composer.savedDrafts if d['subject']=='Vraag over de oefening')
 assert 'font-weight:700' in features.composer.draftHtml or '<b>' in features.composer.draftHtml,features.composer.draftHtml
 QMetaObject.invokeMethod(composer,'dismiss');QTest.qWait(200)
 assert features.composer.newDraft() and features.composer.resumeDraft(draft['id'])
 QMetaObject.invokeMethod(composer,'open');QTest.qWait(200)
 assert 'font-weight:700' in body.property('text') or '<b>' in body.property('text'),body.property('text')
 manifest['composer_toolbar_bold_save_reopen']=True
 add=composer.findChild(QObject,'addToRecipient');QMetaObject.invokeMethod(add,'clicked');QTest.qWait(150)
 features.composer._set_choices([dict(name='Aleksandra Wiśniewska-Kowalczyk',detail='Leerkracht · synthetische school',identity=(123,0,0),query='synthetic',coaccount=False)])
 QTest.qWait(150);snap('composer-recipient-picker')
 assert composer.findChild(QObject,'recipientDropdown').property('visible')
 choice=next((item for item in items(composer.findChild(QObject,'recipientDropdown').property('contentItem')) if item.objectName()=='recipientChoice'),None);assert choice
 QMetaObject.invokeMethod(choice,'clicked');QTest.qWait(150)
 assert features.composer.selectedRecipients
 manifest['composer_native_recipient_pick']=True
 QMetaObject.invokeMethod(composer,'dismiss');QTest.qWait(200)
 window.showNormal();window.resize(760,600);theme.setProperty('textScale',1.35);QTest.qWait(250)
 QMetaObject.invokeMethod(composer,'open');QTest.qWait(250);snap('composer-compact')
 manifest['compact_focus_before']=bool(composer.property('visible'))
 body.forceActiveFocus(Qt.TabFocusReason);QTest.qWait(250);manifest['compact_focus_after']=bool(composer.property('visible'))
 QMetaObject.invokeMethod(composer,'revealFocus');QTest.qWait(250);snap('composer-compact-editor')
 manifest['composer_compact_editor_focus']=body.hasActiveFocus()
 assert body.hasActiveFocus()
 editor_y=body.mapToScene(QPointF(0,0)).y()
 assert 40<=editor_y<composer.property('height')-80,('Focused editor must be visible above footer',editor_y,composer.property('height'))
 QMetaObject.invokeMethod(composer,'dismiss');QTest.qWait(200)
finally:
 manifest.update(blocked_jobs=blocked,qml_warnings=warnings)
 (evidence/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 window.close();backend.shutdown();QTest.qWait(100);del engine;external.stop();mock.stop();sandbox.cleanup()
assert not warnings,warnings
print(json.dumps(manifest,indent=2))
