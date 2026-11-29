# Menu and language verification

Removed the Smartschool global navigation rail, duplicate page actions and Settings section tabs. Removed duplicate folder New/Refresh and rail Refresh actions in Messages. Global sync refreshes the selected message folder; New message remains on its action rail. Preserved teacher replacement access in the top bar.

English/Dutch is saved independently of appearance, with localized controls, dates and generated task summaries. User/school content retains its source language. Settings controls have rounded tracks/knobs, centered segment labels and increased padding.

104 focused unit tests passed; four language/dictionary tests passed separately. The full screenshot matrix completed both modes, both languages, 100/135% text and minimum/maximized sizes without QML warnings. Its later replacement-entry assertion used an English caption after ending in Dutch and was corrected in the focused checks. Latest eight screenshots and all focused checks pass: narrow topbar avoids window controls, language enums, search/settings, contextual sync, saved language and fresh Backend/QML engine restore. Final Main component compiles.

No live operations or package rebuild. Opening the embedded replacement viewer terminated the test process in this environment; the existing action hook is retained and viewer internals were not modified or certified in this pass.
