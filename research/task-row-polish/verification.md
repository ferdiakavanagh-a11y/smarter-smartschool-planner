# T04 task-row polish

Smartschool task rows now use tighter vertical spacing, quieter single-line previews, smaller date text, and neutral labelled notes. Course/title emphasis and every existing control remain. Visible checkboxes are smaller; their 36 × 36 clickable area is unchanged. Missed/completed lists use the same density treatment. Liquid Glass styling, T01 page organization and A03 setup layout remain unchanged.

Native before/after measurements at 100%: normal example rows 98 → 89px; a row containing a note 118 → 107px. All text still scales with the user's text-size setting.

Evidence: [before manifest](before/manifest.json), [after manifest](after/manifest.json), [compact main rows at 135%](after/tasks-compact135-rows.png), [compact missed list](after/missed-compact135.png). Checkbox, pin and Focus bounds are recorded within the compact viewport. The capture runs report no QML warnings.

Checks: three collection unit tests passed. The existing native task-motion checks passed in both Smartschool and Liquid Glass, with 75 frame samples each, preserving assertions for completion by pointer/keyboard, immediate local persistence, reflow, rapid Undo, collection restore and reduced motion.

The test click helper now forces pending layout polish before mapping native pointer coordinates. Diagnosis showed a popup list still at its provisional 120px height before polish, shifting a checkbox from y179 to y153 after the final 534px layout. No behavioral assertions or timing thresholds were removed to obtain passing results.

No real school data, network jobs or account actions were used. The executable was not rebuilt.
