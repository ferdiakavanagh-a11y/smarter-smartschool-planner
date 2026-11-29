# Apple design and motion review

Smartschool stays flat and opaque by user instruction. Use the skill for predictable feedback, continuity, readable hierarchy and reduced motion, without importing glass materials.

|Location|Today|Purpose|Frequency|Recipe and reduced motion|
|---|---|---|---|---|
|GlassComboBox.qml|Source control vanishes before a detached menu|Spatial consistency|Tens/day|Reuse existing pointer-only 220ms OutCubic reveal and160ms return at source y=0 in both modes; keep source until morph covers it. Keyboard/reducedmotion immediate geometry.|
|Main.qml GlobalAction|Hover only, no press feedback|Feedback|Tens/day|Immediate pressed colour and0.97 scale;120ms OutCubic release fromcurrentvalue. Reducedmotion colouronly.|
|Main.qml navigation|Selected fill switches abruptly, no pressed state|Feedback|Tens/day|Immediate pressedfill,120ms colour settle. No delayedpage navigation. Reducedmotion same instantfeedback.|
|Shared sheets|Existing symmetrical200/140ms opacity+smallscale|Prevent jarringchange|Occasional|Reuse existing transition; preserveinput/reversal anduseopacityonlywithreducedmotion.|

Rejected: calendar/result data animation (functional data must stay still); page-navigation slides (frequent navigation, no delay); decorative glow/cursor effects (no purpose); staggered inbox rows (functional dense reading); addedbounce (no momentumgesture).

Verdict: a small amount of reused motion is enough. Highestleverage is preserving the dropdown source while the menu expands. Implementation is performed as the separate user-authorized fix, after this read-only opportunity report.
