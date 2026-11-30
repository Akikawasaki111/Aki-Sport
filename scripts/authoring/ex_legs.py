from ex_core import X, T

# ============================== QUADRIZEPS / BEINE ==============================
T('squat',
  ['{setup_de}',
   'Füße etwa schulterbreit, Zehen leicht nach außen.',
   'Tief einatmen, Rumpf anspannen.',
   'Hüfte nach hinten unten senken, Knie folgen der Richtung der Zehen.',
   'Mindestens bis die Oberschenkel waagerecht sind, Rücken bleibt gerade.',
   'Aus der Mitte des Fußes kraftvoll nach oben drücken.'],
  ['{setup_en}',
   'Feet about shoulder-width, toes turned out slightly.',
   'Take a deep breath and brace your core.',
   'Sit your hips back and down, knees tracking over your toes.',
   'Go at least until your thighs are parallel, back stays flat.',
   'Drive up powerfully through your midfoot.'],
  ['Knie fallen nach innen.', 'Fersen heben ab.', 'Runder Rücken in der Tiefe.', 'Hüfte steigt schneller als die Brust.'],
  ['Knees caving in.', 'Heels lifting.', 'Rounded back at the bottom.', 'Hips rising faster than the chest.'],
  ['{tip_de}'], ['{tip_en}'], 'brace')
T('machine_squat',
  ['{setup_de}',
   'Füße schulterbreit auf der Plattform, Rücken fest an der Lehne.',
   'Sicherung lösen und kontrolliert in die Tiefe gehen.',
   'Bis die Oberschenkel mindestens waagerecht sind.',
   'Über die ganze Fußsohle nach oben drücken, Knie nicht ganz durchstrecken.'],
  ['{setup_en}',
   'Feet shoulder-width on the platform, back firmly against the pad.',
   'Release the safety and lower under control.',
   'Go until your thighs are at least parallel.',
   'Press up through your whole foot without locking your knees hard.'],
  ['Gesäß löst sich unten von der Lehne.', 'Knie fallen nach innen.'],
  ['Hips lifting off the pad at the bottom.', 'Knees caving in.'],
  ['{tip_de}'], ['{tip_en}'], 'brace')
T('leg_press',
  ['Auf die Beinpresse setzen, Rücken und Gesäß fest am Polster.',
   'Füße schulterbreit in die Mitte der Plattform.',
   'Sicherung lösen und die Plattform kontrolliert absenken, bis die Knie etwa 90° gebeugt sind.',
   'Über die ganze Fußsohle zurückdrücken.',
   'Oben die Knie nicht durchdrücken.'],
  ['Sit in the leg press with your back and hips firmly against the pad.',
   'Place your feet shoulder-width in the middle of the platform.',
   'Release the safety and lower the platform under control until your knees are about 90°.',
   'Press back up through your whole foot.',
   'Do not lock your knees at the top.'],
  ['Gesäß rollt unten vom Polster.', 'Knie schnappen oben durch.', 'Knie fallen nach innen.'],
  ['Hips rolling off the pad at the bottom.', 'Snapping the knees straight at the top.', 'Knees caving in.'],
  ['Füße weiter oben betonen Gesäß und Beinbeuger, weiter unten die Oberschenkelvorderseite.'], ['Feet higher target glutes and hamstrings, lower targets the quads.'], 'brace')
T('leg_extension',
  ['Lehne so einstellen, dass die Knie auf Höhe der Drehachse liegen.',
   'Polster vorn knapp über den Knöcheln.',
   'Beine strecken, bis sie gerade sind.',
   'Oben kurz die Oberschenkelvorderseite anspannen.',
   'Langsam zurück.'],
  ['Adjust the backrest so your knees line up with the pivot.',
   'Front pad just above your ankles.',
   'Extend your legs until straight.',
   'Squeeze your quads briefly at the top.',
   'Return slowly.'],
  ['Mit Schwung hochkicken.', 'Gesäß hebt vom Sitz ab.'],
  ['Kicking up with momentum.', 'Hips lifting off the seat.'],
  ['Langsame Rückbewegung verstärkt den Trainingsreiz.'], ['A slow lowering phase increases the stimulus.'])
T('lunge',
  ['{setup_de}',
   '{step_de}',
   'Beide Knie beugen, bis das hintere Knie knapp über dem Boden ist.',
   'Vorderes Knie bleibt über dem Fuß, Oberkörper aufrecht.',
   '{back_de}'],
  ['{setup_en}',
   '{step_en}',
   'Bend both knees until the back knee is just above the floor.',
   'Front knee stays over the foot, torso upright.',
   '{back_en}'],
  ['Vorderes Knie fällt nach innen.', 'Zu kurzer Schritt, die Ferse hebt ab.', 'Oberkörper kippt nach vorn.'],
  ['Front knee caving in.', 'Step too short so the heel lifts.', 'Torso tipping forward.'],
  ['Halte dich zu Beginn für das Gleichgewicht irgendwo fest.'], ['Hold onto something for balance at first.'])
T('lateral_lunge',
  ['Breit stehen, Zehen nach vorn oder leicht außen.',
   'Gewicht auf ein Bein verlagern und dieses beugen, Hüfte nach hinten.',
   'Das andere Bein bleibt gestreckt, beide Füße flach am Boden.',
   'Über das gebeugte Bein zurück in die Mitte drücken.',
   'Seiten abwechseln oder Satz pro Seite.'],
  ['Stand wide, toes forward or slightly out.',
   'Shift your weight onto one leg and bend it, hips back.',
   'The other leg stays straight, both feet flat.',
   'Push back to the middle through the bent leg.',
   'Alternate sides or do one side per set.'],
  ['Knie zeigt nach innen.', 'Ferse des gebeugten Beins hebt ab.'],
  ['Knee pointing inward.', 'Heel of the bent leg lifting.'],
  ['Dehnt gleichzeitig die Adduktoren des gestreckten Beins.'], ['Also stretches the adductors of the straight leg.'])
T('step_up',
  ['Vor eine stabile Box oder Bank stellen, {prop_de}',
   'Einen Fuß komplett auf die Box setzen.',
   'Über das obere Bein hochdrücken, bis du aufrecht auf der Box stehst.',
   'Das hintere Bein nur mitnehmen, nicht abdrücken.',
   'Kontrolliert wieder absteigen.'],
  ['Stand in front of a sturdy box or bench, {prop_en}',
   'Place one whole foot on the box.',
   'Drive up through the top leg until you stand tall on the box.',
   'Only bring the trailing leg along, do not push off with it.',
   'Step back down under control.'],
  ['Mit dem hinteren Bein abspringen.', 'Box zu hoch, die Hüfte kippt.'],
  ['Pushing off with the back leg.', 'Box too high so the hip tilts.'],
  ['Kniehöhe der Box ist ein guter Start.'], ['A box at knee height is a good start.'])
T('pistol',
  ['Auf einem Bein stehen, das andere Bein gestreckt nach vorn.',
   'Arme nach vorn als Gegengewicht.',
   'Langsam auf dem Standbein in die tiefe Hocke gehen.',
   'Ferse bleibt am Boden, Knie über dem Fuß.',
   'Kraftvoll zurück nach oben drücken.'],
  ['Stand on one leg with the other leg straight in front.',
   'Arms forward as a counterweight.',
   'Lower slowly into a deep squat on the standing leg.',
   'Keep the heel down and the knee over the foot.',
   'Drive back up powerfully.'],
  ['Ferse hebt ab.', 'Knie fällt nach innen.', 'Unten fallen lassen.'],
  ['Heel lifting.', 'Knee caving in.', 'Dropping into the bottom.'],
  ['Zum Lernen auf eine Box setzen und wieder aufstehen.'], ['To learn it, squat down to a box and stand back up.'])
T('sissy',
  ['Aufrecht stehen, mit einer Hand an einer Stange oder Wand festhalten.',
   'Auf die Fußballen gehen.',
   'Knie nach vorn schieben und den Körper nach hinten lehnen, Hüfte bleibt gestreckt.',
   'So weit absenken, wie es kontrolliert geht.',
   'Über die Oberschenkelvorderseite zurück nach oben.'],
  ['Stand tall and hold a post or wall with one hand.',
   'Rise onto the balls of your feet.',
   'Push your knees forward and lean back, keeping your hips extended.',
   'Lower as far as you can control.',
   'Return to the top using your quads.'],
  ['Hüfte knickt ein, dann wird es eine normale Kniebeuge.', 'Zu schnell zu tief bei empfindlichen Knien.'],
  ['Bending at the hips so it turns into a normal squat.', 'Going too deep too fast with sensitive knees.'],
  ['Langsam herantasten, die Übung ist sehr knieintensiv.'], ['Ease into it, it is very demanding on the knees.'])
T('wall_sit',
  ['Mit dem Rücken an eine Wand lehnen.',
   'Füße etwa einen halben Meter vor die Wand setzen.',
   'An der Wand hinunterrutschen, bis Knie und Hüfte etwa 90° gebeugt sind.',
   'Rücken flach an der Wand, Gewicht auf den Fersen.',
   'Position halten.'],
  ['Lean your back against a wall.',
   'Place your feet about half a meter in front of the wall.',
   'Slide down until your knees and hips are bent about 90°.',
   'Back flat on the wall, weight on your heels.',
   'Hold the position.'],
  ['Knie vor den Zehen.', 'Hände auf den Oberschenkeln abstützen.'],
  ['Knees in front of the toes.', 'Resting your hands on your thighs.'],
  ['Mit einer Scheibe auf den Oberschenkeln wird es schwerer.'], ['A plate on your thighs makes it harder.'], 'hold')

Q = 'quads'
SQ = lambda d, e, td, te: dict(setup_de=d, setup_en=e, tip_de=td, tip_en=te)
X(Q, 'barbell-back-squat', 'Kniebeuge (Langhantel, High Bar)', 'Barbell Back Squat (High Bar)', ['Kniebeuge', 'Squat', 'Back Squat', 'High Bar Squat', 'Kniebeugen'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings', 'adductors', 'lower_back'], ['barbell', 'rack'], 2, 'weight_reps', 4, [5, 8], ('squat', {'style': 'back'}), 'squat', sub=SQ('Langhantel hoch auf den oberen Trapezmuskel legen und aus dem Rack heben.', 'Place the bar high on your upper traps and unrack it.', 'Drücke die Knie aktiv nach außen.', 'Actively push your knees out.'))
X(Q, 'low-bar-back-squat', 'Kniebeuge (Langhantel, Low Bar)', 'Low-Bar Back Squat', ['Low Bar Squat', 'Low Bar Kniebeuge'], 'strength', 'compound', 'squat', ['glutes', 'quads'], ['hamstrings', 'adductors', 'lower_back'], ['barbell', 'rack'], 3, 'weight_reps', 4, [3, 6], ('squat', {'style': 'low_bar'}), 'squat', var='barbell-back-squat', sub=SQ('Langhantel tiefer auf die hinteren Schultern legen, Griff etwas enger.', 'Place the bar lower across your rear delts, grip a bit narrower.', 'Der Oberkörper neigt sich stärker vor, das ist bei Low Bar normal.', 'Your torso leans further forward, which is normal for low bar.'))
X(Q, 'front-squat', 'Frontkniebeuge', 'Front Squat', ['Frontkniebeuge', 'Front Squat', 'Frontsquat'], 'strength', 'compound', 'squat', ['quads'], ['glutes', 'upper_back', 'abs'], ['barbell', 'rack'], 3, 'weight_reps', 4, [4, 8], ('squat', {'style': 'front'}), 'squat', var='barbell-back-squat', sub=SQ('Langhantel vorn auf die Schultern legen, Ellbogen hoch nach vorn.', 'Rest the bar on the front of your shoulders, elbows high and forward.', 'Ellbogen oben halten, sonst rollt die Stange nach vorn.', 'Keep your elbows up or the bar rolls forward.'))
X(Q, 'goblet-squat', 'Goblet Squat', 'Goblet Squat', ['Goblet Kniebeuge', 'Kelch Kniebeuge'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['abs', 'adductors'], ['dumbbell'], 1, 'weight_reps', 3, [8, 15], ('squat', {'style': 'goblet'}), 'squat', var='barbell-back-squat', sub=SQ('Kurzhantel oder Kettlebell senkrecht vor der Brust halten.', 'Hold a dumbbell or kettlebell vertically in front of your chest.', 'Ideal, um die Kniebeuge zu lernen.', 'Ideal for learning the squat.'))
X(Q, 'zercher-squat', 'Zercher Squat', 'Zercher Squat', ['Zercher Kniebeuge'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['upper_back', 'abs', 'biceps'], ['barbell', 'rack'], 3, 'weight_reps', 3, [5, 8], ('squat', {'style': 'zercher'}), 'squat', var='barbell-back-squat', sub=SQ('Langhantel in die Armbeugen legen, Hände vor der Brust verschränken.', 'Cradle the bar in the crook of your elbows, hands together in front of your chest.', 'Ein Polster um die Stange schont die Armbeugen.', 'A pad on the bar spares your elbow creases.'))
MS = lambda d, e, td='Fußposition variieren, um den Schwerpunkt zu verändern.', te='Change your foot position to shift the emphasis.': dict(setup_de=d, setup_en=e, tip_de=td, tip_en=te)
X(Q, 'smith-machine-squat', 'Kniebeuge (Multipresse)', 'Smith Machine Squat', ['Smith Kniebeuge', 'Multipresse Kniebeuge'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings', 'adductors'], ['smith_machine'], 1, 'weight_reps', 3, [8, 12], ('squat', {'style': 'smith'}), 'machine_squat', var='barbell-back-squat', sub=MS('Stange der Multipresse auf den oberen Rücken legen, Füße etwas vor der Stange.', 'Place the Smith bar on your upper back with your feet slightly in front of it.'))
X(Q, 'hack-squat', 'Hackenschmidt-Kniebeuge', 'Hack Squat', ['Hackenschmidt', 'Hack Squat', 'Hackenschmidt Kniebeuge'], 'strength', 'compound', 'squat', ['quads'], ['glutes', 'adductors'], ['machine'], 1, 'weight_reps', 3, [8, 12], ('squat', {'style': 'hack'}), 'machine_squat', var='barbell-back-squat', sub=MS('Rücken an das Polster der Hackenschmidt-Maschine, Schultern unter die Polster.', 'Back against the hack squat pad, shoulders under the pads.'))
X(Q, 'leg-press-45', 'Beinpresse 45°', '45° Leg Press', ['Beinpresse', 'Leg Press', 'Beinpresse schräg'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings', 'adductors'], ['machine'], 1, 'weight_reps', 3, [8, 15], ('leg_press', {'pos': '45'}), 'leg_press')
X(Q, 'horizontal-leg-press', 'Beinpresse horizontal', 'Horizontal Leg Press', ['Sitzende Beinpresse', 'Seated Leg Press'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings'], ['machine'], 1, 'weight_reps', 3, [10, 15], ('leg_press', {'pos': 'horizontal'}), 'leg_press', var='leg-press-45')
X(Q, 'leg-extension', 'Beinstrecker', 'Leg Extension', ['Beinstrecker', 'Leg Extension', 'Beinstreckmaschine'], 'strength', 'isolation', 'squat', ['quads'], [], ['machine'], 1, 'weight_reps', 3, [10, 15], ('extension', {'pos': 'leg_ext'}), 'leg_extension')
LU = lambda sd, se, std, ste, bd, be: dict(setup_de=sd, setup_en=se, step_de=std, step_en=ste, back_de=bd, back_en=be)
X(Q, 'bulgarian-split-squat', 'Bulgarische Split-Kniebeuge', 'Bulgarian Split Squat', ['Bulgarian Split Squat', 'Bulgarische Kniebeuge', 'BSS'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings', 'adductors'], ['dumbbell', 'bench'], 2, 'weight_reps', 3, [8, 12], ('lunge', {'style': 'bulgarian', 'prop': 'dumbbell'}), 'lunge', uni=True, var='split-squat', sub=LU('Mit dem Rücken zu einer Bank stehen, Kurzhanteln in den Händen.', 'Stand with your back to a bench, dumbbells in your hands.', 'Einen Fuß hinter dir mit dem Spann auf die Bank legen, vorderer Fuß weit genug vorn.', 'Rest the top of one foot on the bench behind you, front foot far enough forward.', 'Über das vordere Bein nach oben drücken.', 'Drive up through the front leg.'))
X(Q, 'split-squat', 'Split Squat', 'Split Squat', ['Split Squat', 'Statische Ausfallschritte'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings'], ['dumbbell'], 1, 'weight_reps', 3, [8, 12], ('lunge', {'style': 'split', 'prop': 'dumbbell'}), 'lunge', uni=True, sub=LU('Aufrecht stehen, Kurzhanteln in den Händen.', 'Stand tall with dumbbells in your hands.', 'Einen großen Schritt nach vorn machen und die Füße dort lassen.', 'Take a big step forward and keep your feet there.', 'Über das vordere Bein nach oben drücken, die Füße bleiben stehen.', 'Drive up through the front leg, feet stay in place.'))
X(Q, 'forward-lunge', 'Ausfallschritte vorwärts', 'Forward Lunge', ['Ausfallschritte', 'Lunges', 'Ausfallschritt'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings', 'adductors'], ['dumbbell'], 1, 'weight_reps', 3, [8, 12], ('lunge', {'style': 'forward', 'prop': 'dumbbell'}), 'lunge', uni=True, var='split-squat', sub=LU('Aufrecht stehen, Kurzhanteln in den Händen oder ohne Gewicht.', 'Stand tall with dumbbells in your hands or bodyweight only.', 'Einen großen Schritt nach vorn machen.', 'Take a big step forward.', 'Über das vordere Bein kraftvoll zurück in den Stand drücken.', 'Push back powerfully through the front leg to standing.'))
X(Q, 'reverse-lunge', 'Ausfallschritte rückwärts', 'Reverse Lunge', ['Reverse Lunge', 'Rückwärts Ausfallschritt'], 'strength', 'compound', 'squat', ['glutes', 'quads'], ['hamstrings'], ['dumbbell'], 1, 'weight_reps', 3, [8, 12], ('lunge', {'style': 'reverse', 'prop': 'dumbbell'}), 'lunge', uni=True, var='forward-lunge', sub=LU('Aufrecht stehen, Kurzhanteln in den Händen.', 'Stand tall with dumbbells in your hands.', 'Einen großen Schritt nach hinten machen.', 'Take a big step backward.', 'Über das vordere Bein zurück in den Stand ziehen.', 'Pull yourself back to standing through the front leg.'))
X(Q, 'walking-lunge', 'Gehende Ausfallschritte', 'Walking Lunge', ['Walking Lunges', 'Gehende Lunges'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings', 'adductors'], ['dumbbell'], 2, 'weight_reps', 3, [10, 20], ('lunge', {'style': 'walking', 'prop': 'dumbbell'}), 'lunge', uni=True, var='forward-lunge', sub=LU('Aufrecht stehen, Kurzhanteln in den Händen, genug Platz nach vorn.', 'Stand tall with dumbbells, with enough space ahead.', 'Einen großen Schritt nach vorn machen.', 'Take a big step forward.', 'Mit dem hinteren Bein direkt in den nächsten Schritt nach vorn gehen.', 'Bring the back leg straight through into the next step.'))
X(Q, 'lateral-lunge', 'Seitliche Ausfallschritte (Lateral Lunge)', 'Lateral Lunge', ['Lateral Lunge', 'Seitlicher Ausfallschritt', 'Side Lunge'], 'strength', 'compound', 'squat', ['quads', 'adductors', 'glutes'], ['hamstrings'], ['none'], 1, 'reps', 3, [8, 12], ('lateral_lunge', {}), 'lateral_lunge', uni=True)
X(Q, 'box-step-up', 'Step-ups (Box)', 'Box Step-up', ['Step-ups', 'Aufsteiger', 'Step Up'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings', 'calves'], ['box', 'dumbbell'], 1, 'weight_reps', 3, [8, 12], ('step_up', {'prop': 'dumbbell'}), 'step_up', uni=True, sub=dict(prop_de='Kurzhanteln in den Händen.', prop_en='holding dumbbells.'))
X(Q, 'pistol-squat', 'Pistol Squat', 'Pistol Squat', ['Pistol', 'Einbeinige Kniebeuge'], 'calisthenics', 'compound', 'squat', ['quads', 'glutes'], ['abs', 'calves'], ['none'], 3, 'reps', 3, [3, 8], ('single_leg_squat', {'style': 'pistol'}), 'pistol', uni=True)
X(Q, 'sissy-squat', 'Sissy Squat', 'Sissy Squat', ['Sissy Kniebeuge'], 'calisthenics', 'isolation', 'squat', ['quads'], ['abs'], ['none'], 3, 'reps', 3, [8, 15], ('single_leg_squat', {'style': 'sissy'}), 'sissy')
X(Q, 'wall-sit', 'Wall Sit', 'Wall Sit', ['Wandsitzen', 'Stuhl an der Wand'], 'strength', 'isolation', 'static', ['quads'], ['glutes'], ['none'], 1, 'time', 3, None, ('squat', {'style': 'wall'}), 'wall_sit')
X(Q, 'box-squat', 'Box Squat', 'Box Squat', ['Box Kniebeuge', 'Kniebeuge auf Box'], 'strength', 'compound', 'squat', ['glutes', 'quads'], ['hamstrings', 'lower_back'], ['barbell', 'rack', 'box'], 2, 'weight_reps', 4, [3, 6], ('squat', {'style': 'box'}), 'squat', var='barbell-back-squat', sub=SQ('Langhantel auf den oberen Rücken legen, eine Box steht auf Kniehöhe hinter dir.', 'Place the bar on your upper back with a knee-height box behind you.', 'Auf der Box kurz sitzen, ohne die Spannung zu verlieren.', 'Sit briefly on the box without losing tension.'))
X(Q, 'pause-squat', 'Pause Squat', 'Pause Squat', ['Pausen Kniebeuge', 'Paused Squat'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['hamstrings', 'lower_back'], ['barbell', 'rack'], 2, 'weight_reps', 4, [3, 6], ('squat', {'style': 'pause'}), 'squat', var='barbell-back-squat', sub=SQ('Wie bei der Kniebeuge starten, unten 2 Sekunden still halten.', 'Start like a back squat and hold still for 2 seconds at the bottom.', 'Etwa 20 % weniger Gewicht als bei der normalen Kniebeuge.', 'About 20% less weight than your normal squat.'))
X(Q, 'heels-elevated-squat', 'Cyclist Squat (Fersen erhöht)', 'Heels-Elevated Squat', ['Cyclist Squat', 'Fersen erhöhte Kniebeuge'], 'strength', 'compound', 'squat', ['quads'], ['glutes'], ['dumbbell'], 1, 'weight_reps', 3, [10, 15], ('squat', {'style': 'cyclist'}), 'squat', var='goblet-squat', sub=SQ('Fersen auf einen Keil oder eine Scheibe stellen, Füße eng, Gewicht vor der Brust.', 'Put your heels on a wedge or plate, feet close, weight in front of your chest.', 'Die Knie dürfen weit über die Zehen wandern.', 'Your knees may travel far past your toes.'))
X(Q, 'belt-squat', 'Belt Squat', 'Belt Squat', ['Gürtelkniebeuge', 'Hip Belt Squat'], 'strength', 'compound', 'squat', ['quads', 'glutes'], ['adductors'], ['machine'], 1, 'weight_reps', 3, [8, 12], ('squat', {'style': 'belt'}), 'machine_squat', var='barbell-back-squat', sub=MS('Gürtel mit dem Gewicht um die Hüfte legen und auf die Plattform stellen.', 'Put on the hip belt with the weight attached and stand on the platform.', 'Entlastet die Wirbelsäule komplett.', 'Takes all load off your spine.'))

# ============================== BEINBEUGER ==============================
T('leg_curl',
  ['{setup_de}',
   'Polster knapp über den Fersen.',
   'Unterschenkel durch Beugen der Knie Richtung Gesäß bewegen.',
   'Kurz die Beinbeuger anspannen.',
   'Langsam zurück, bis die Beine fast gestreckt sind.'],
  ['{setup_en}',
   'Pad just above your heels.',
   'Curl your lower legs toward your glutes by bending your knees.',
   'Squeeze your hamstrings briefly.',
   'Return slowly until your legs are almost straight.'],
  ['Hüfte hebt vom Polster ab.', 'Mit Schwung arbeiten.'],
  ['Hips lifting off the pad.', 'Using momentum.'],
  ['Zehen zum Schienbein ziehen hilft vielen, die Beinbeuger besser zu spüren.'], ['Pulling your toes toward your shins helps many people feel the hamstrings better.'])
T('nordic',
  ['Auf eine Matte knien, Fersen unter einem Polster fixieren oder von einem Partner halten lassen.',
   'Körper von Knie bis Kopf gerade, Hüfte gestreckt.',
   'Langsam nach vorn Richtung Boden sinken, so lange es kontrolliert geht.',
   'Mit den Händen abfangen.',
   'Zurück in die Ausgangsposition drücken oder ziehen.'],
  ['Kneel on a mat with your heels locked under a pad or held by a partner.',
   'Keep a straight line from knees to head, hips extended.',
   'Lower slowly toward the floor for as long as you can control it.',
   'Catch yourself with your hands.',
   'Push or pull yourself back to the start.'],
  ['Hüfte knickt ein.', 'Zu schnelles Fallen.'],
  ['Bending at the hips.', 'Falling too fast.'],
  ['Sehr intensiv, mit wenigen Wiederholungen beginnen.'], ['Very intense, start with few reps.'], 'core')
T('ghr',
  ['Knie hinter das Polster, Füße fest gegen die Fußplatte.',
   'Oberkörper aufrecht, Hüfte gestreckt.',
   'Körper kontrolliert nach vorn absenken, bis er etwa waagerecht ist.',
   'Mit den Beinbeugern zurück in die aufrechte Position ziehen.'],
  ['Knees behind the pad, feet pressed against the footplate.',
   'Torso upright, hips extended.',
   'Lower your body forward under control until about horizontal.',
   'Pull yourself back upright with your hamstrings.'],
  ['Hüfte beugt sich statt gestreckt zu bleiben.', 'Schwung von unten.'],
  ['Bending at the hips instead of staying extended.', 'Bouncing from the bottom.'],
  ['Hände vor der Brust machen es leichter als über dem Kopf.'], ['Hands at your chest make it easier than overhead.'], 'core')
T('ball_curl',
  ['Auf den Rücken legen, Fersen auf einen Gymnastikball.',
   'Hüfte anheben, bis der Körper eine gerade Linie bildet.',
   'Ball mit den Fersen Richtung Gesäß rollen, Hüfte bleibt oben.',
   'Langsam wieder ausrollen.'],
  ['Lie on your back with your heels on a stability ball.',
   'Lift your hips until your body forms a straight line.',
   'Roll the ball toward your glutes with your heels, hips stay up.',
   'Roll it back out slowly.'],
  ['Hüfte sinkt ab.', 'Zu schnell.'],
  ['Hips dropping.', 'Going too fast.'],
  ['Einbeinig wird es deutlich schwerer.'], ['Single-leg is much harder.'], 'core')
T('single_rdl',
  ['Auf einem Bein stehen, Knie leicht gebeugt, Gewicht in der gegenüberliegenden Hand.',
   'Oberkörper nach vorn neigen, das freie Bein gestreckt nach hinten heben.',
   'Oberkörper und Bein bilden eine Linie, Hüfte bleibt gerade.',
   'Bis zur Dehnung im Standbein absenken.',
   'Über Gesäß und Beinbeuger zurück aufrichten.'],
  ['Stand on one leg, knee slightly bent, weight in the opposite hand.',
   'Lean forward and raise your free leg straight behind you.',
   'Torso and leg form one line, hips stay level.',
   'Lower until you feel the stretch in the standing leg.',
   'Stand back up using your glutes and hamstrings.'],
  ['Hüfte dreht sich auf.', 'Runder Rücken.'],
  ['Hip opening up.', 'Rounded back.'],
  ['Blick auf einen Punkt am Boden hilft beim Gleichgewicht.'], ['Looking at a spot on the floor helps balance.'])
T('kb_swing',
  ['Etwas breiter als hüftbreit stehen, Kettlebell vor den Füßen.',
   'Mit geradem Rücken greifen und die Kettlebell zwischen den Beinen nach hinten schwingen.',
   'Hüfte explosiv nach vorn strecken, die Kettlebell schwingt nach vorn.',
   '{top_de}',
   'Kettlebell zurückfallen lassen und die Hüfte wieder nach hinten schieben.'],
  ['Stand a bit wider than hip-width with the kettlebell in front of your feet.',
   'Grab it with a flat back and hike it back between your legs.',
   'Snap your hips forward explosively so the kettlebell swings forward.',
   '{top_en}',
   'Let it fall back and push your hips back again.'],
  ['Aus den Armen heben statt aus der Hüfte.', 'Kniebeuge statt Hüftbeuge.', 'Runder Rücken unten.'],
  ['Lifting with the arms instead of the hips.', 'Squatting instead of hinging.', 'Rounded back at the bottom.'],
  ['Die Arme sind nur Seile, die Hüfte ist der Motor.'], ['Your arms are just ropes, your hips are the engine.'], 'power')

H = 'hamstrings'
LC = lambda d, e: dict(setup_de=d, setup_en=e)
X(H, 'lying-leg-curl', 'Beinbeuger liegend', 'Lying Leg Curl', ['Beinbeuger', 'Leg Curl', 'Beinbeuger liegend'], 'strength', 'isolation', 'hinge', ['hamstrings'], ['calves'], ['machine'], 1, 'weight_reps', 3, [10, 15], ('leg_curl', {'pos': 'lying'}), 'leg_curl', sub=LC('Bäuchlings auf die Maschine legen, Knie knapp über der Polsterkante.', 'Lie face down on the machine with your knees just past the pad edge.'))
X(H, 'seated-leg-curl', 'Beinbeuger sitzend', 'Seated Leg Curl', ['Sitzender Beinbeuger'], 'strength', 'isolation', 'hinge', ['hamstrings'], ['calves'], ['machine'], 1, 'weight_reps', 3, [10, 15], ('leg_curl', {'pos': 'seated'}), 'leg_curl', var='lying-leg-curl', sub=LC('Hinsetzen, Knie auf Höhe der Drehachse, Oberschenkelpolster fest schließen.', 'Sit with your knees at the pivot and lock the thigh pad down firmly.'))
X(H, 'standing-leg-curl', 'Beinbeuger stehend einbeinig', 'Standing Single-Leg Curl', ['Stehender Beinbeuger'], 'strength', 'isolation', 'hinge', ['hamstrings'], ['calves'], ['machine'], 1, 'weight_reps', 3, [10, 15], ('leg_curl', {'pos': 'standing'}), 'leg_curl', uni=True, var='lying-leg-curl', sub=LC('An die Maschine stellen, Oberschenkel am Polster, ein Bein unter der Rolle.', 'Stand at the machine, thigh against the pad, one leg under the roller.'))
X(H, 'nordic-hamstring-curl', 'Nordic Hamstring Curl', 'Nordic Hamstring Curl', ['Nordic Curl', 'Nordics', 'Nordischer Beinbeuger'], 'calisthenics', 'isolation', 'hinge', ['hamstrings'], ['glutes', 'calves'], ['none'], 3, 'reps', 3, [3, 8], ('hyperextension', {'style': 'nordic'}), 'nordic')
X(H, 'single-leg-romanian-deadlift', 'Einbeiniges Rumänisches Kreuzheben', 'Single-Leg Romanian Deadlift', ['Einbeiniges RDL', 'Single Leg RDL'], 'strength', 'compound', 'hinge', ['hamstrings', 'glutes'], ['lower_back', 'abductors'], ['dumbbell'], 2, 'weight_reps', 3, [8, 12], ('hinge', {'style': 'single_leg'}), 'single_rdl', uni=True, var='dumbbell-romanian-deadlift')
X(H, 'stiff-leg-deadlift', 'Steifbeiniges Kreuzheben', 'Stiff-Leg Deadlift', ['Stiff Leg Deadlift', 'Kreuzheben gestreckte Beine'], 'strength', 'compound', 'hinge', ['hamstrings'], ['glutes', 'lower_back'], ['barbell'], 2, 'weight_reps', 3, [8, 10], ('hinge', {'style': 'stiff'}), 'rdl', var='barbell-romanian-deadlift')
X(H, 'stability-ball-leg-curl', 'Stability Ball Leg Curl', 'Stability Ball Leg Curl', ['Ball Beinbeuger', 'Swiss Ball Curl'], 'strength', 'isolation', 'hinge', ['hamstrings'], ['glutes', 'abs'], ['none'], 2, 'reps', 3, [10, 15], ('leg_curl', {'pos': 'ball'}), 'ball_curl')
X(H, 'glute-ham-raise', 'Glute-Ham Raise', 'Glute-Ham Raise', ['GHR', 'Glute Ham Raise'], 'strength', 'compound', 'hinge', ['hamstrings', 'glutes'], ['calves'], ['machine'], 3, 'reps', 3, [5, 10], ('hyperextension', {'style': 'ghr'}), 'ghr', var='nordic-hamstring-curl')

# ============================== GESÄSS ==============================
T('hip_thrust',
  ['{setup_de}',
   'Füße hüftbreit, so weit vorn, dass die Schienbeine oben senkrecht stehen.',
   'Kinn leicht zur Brust, Blick nach vorn.',
   'Hüfte über die Fersen nach oben drücken, bis der Körper von Knie bis Schulter gerade ist.',
   'Oben das Gesäß fest anspannen und kurz halten.',
   'Hüfte kontrolliert absenken.'],
  ['{setup_en}',
   'Feet hip-width, far enough forward that your shins are vertical at the top.',
   'Tuck your chin slightly, eyes forward.',
   'Drive your hips up through your heels until your body is straight from knees to shoulders.',
   'Squeeze your glutes hard and hold briefly at the top.',
   'Lower your hips under control.'],
  ['Oben ins Hohlkreuz überstrecken.', 'Druck über die Zehen statt die Fersen.', 'Knie fallen nach innen.'],
  ['Hyperextending the lower back at the top.', 'Pushing through the toes instead of the heels.', 'Knees caving in.'],
  ['{tip_de}'], ['{tip_en}'], 'core')
T('kickback_glute',
  ['{setup_de}',
   'Rumpf fest, Rücken gerade.',
   'Bein mit angespanntem Gesäß nach hinten oben strecken.',
   'Oben kurz halten.',
   'Langsam zurück, ohne das Gewicht abzulegen.'],
  ['{setup_en}',
   'Core braced, back flat.',
   'Extend your leg back and up with your glutes tight.',
   'Hold briefly at the top.',
   'Return slowly without resting the weight.'],
  ['Ins Hohlkreuz ausweichen.', 'Mit Schwung kicken.'],
  ['Arching the lower back.', 'Kicking with momentum.'],
  ['Die Bewegung kommt aus der Hüfte, nicht aus dem unteren Rücken.'], ['The movement comes from the hip, not the lower back.'])
T('abductor',
  ['{setup_de}',
   '{move_de}',
   'Kurz halten.',
   'Langsam zurück, ohne das Gewicht abzulegen.'],
  ['{setup_en}',
   '{move_en}',
   'Hold briefly.',
   'Return slowly without resting the weight.'],
  ['Mit Schwung arbeiten.', 'Oberkörper wippt mit.'],
  ['Using momentum.', 'Rocking the torso.'],
  ['{tip_de}'], ['{tip_en}'])
T('band_glute',
  ['{setup_de}',
   '{move_de}',
   'Spannung im Band die ganze Zeit halten.',
   'Kontrolliert zurück.'],
  ['{setup_en}',
   '{move_en}',
   'Keep tension on the band the whole time.',
   'Return under control.'],
  ['Becken kippt oder dreht sich.', 'Zu schnell.'],
  ['Pelvis tilting or rotating.', 'Going too fast.'],
  ['Gut als Aufwärmübung vor Kniebeugen.'], ['A good warm-up before squats.'])
T('pull_through',
  ['Mit dem Rücken zum unteren Kabel stehen, Seil zwischen den Beinen greifen.',
   'Ein bis zwei Schritte nach vorn gehen, Füße etwas breiter als hüftbreit.',
   'Hüfte nach hinten schieben, das Seil zieht zwischen den Beinen nach hinten.',
   'Hüfte kraftvoll nach vorn strecken und oben das Gesäß anspannen.'],
  ['Stand with your back to the low cable, holding the rope between your legs.',
   'Walk forward one or two steps, feet slightly wider than hip-width.',
   'Push your hips back as the rope pulls back between your legs.',
   'Drive your hips forward powerfully and squeeze your glutes at the top.'],
  ['Arme ziehen mit.', 'Kniebeuge statt Hüftbeuge.'],
  ['Pulling with the arms.', 'Squatting instead of hinging.'],
  ['Gute Übung, um die Hüftbeuge zu lernen.'], ['A good drill for learning the hip hinge.'], 'core')

GL = 'glutes'
HT = lambda d, e, td, te: dict(setup_de=d, setup_en=e, tip_de=td, tip_en=te)
X(GL, 'barbell-hip-thrust', 'Hip Thrust (Langhantel)', 'Barbell Hip Thrust', ['Hip Thrust', 'Hüftstoß', 'Barbell Hip Thrust'], 'strength', 'compound', 'hinge', ['glutes'], ['hamstrings', 'quads'], ['barbell', 'bench'], 1, 'weight_reps', 4, [8, 12], ('bridge', {'style': 'hip_thrust', 'prop': 'barbell'}), 'hip_thrust', sub=HT('Oberer Rücken an die Bankkante, Langhantel mit Polster über der Hüfte.', 'Upper back against the bench edge, padded barbell across your hips.', 'Ein Polster für die Stange macht die Übung angenehmer.', 'A bar pad makes it much more comfortable.'))
X(GL, 'machine-hip-thrust', 'Hip Thrust (Maschine)', 'Machine Hip Thrust', ['Hip Thrust Maschine', 'Glute Drive'], 'strength', 'compound', 'hinge', ['glutes'], ['hamstrings'], ['machine'], 1, 'weight_reps', 3, [10, 15], ('bridge', {'style': 'hip_thrust'}), 'hip_thrust', var='barbell-hip-thrust', sub=HT('In die Maschine setzen, oberer Rücken an das Polster, Gurt über der Hüfte.', 'Sit in the machine with your upper back on the pad and the belt across your hips.', 'Ideal für hohe Wiederholungen ohne Aufbauzeit.', 'Ideal for high reps without setup time.'))
X(GL, 'single-leg-hip-thrust', 'Hip Thrust einbeinig', 'Single-Leg Hip Thrust', ['Einbeiniger Hip Thrust'], 'strength', 'compound', 'hinge', ['glutes'], ['hamstrings'], ['bench'], 2, 'reps', 3, [8, 12], ('bridge', {'style': 'hip_thrust', 'single': True}), 'hip_thrust', uni=True, var='barbell-hip-thrust', sub=HT('Oberer Rücken an die Bankkante, ein Fuß am Boden, das andere Bein angehoben.', 'Upper back against the bench edge, one foot on the floor, the other leg raised.', 'Becken bleibt gerade und kippt nicht zur Seite.', 'Keep your pelvis level, do not let it tip to the side.'))
X(GL, 'glute-bridge', 'Glute Bridge', 'Glute Bridge', ['Beckenheben', 'Glute Bridge', 'Brücke'], 'strength', 'compound', 'hinge', ['glutes'], ['hamstrings'], ['none'], 1, 'reps', 3, [12, 20], ('bridge', {'style': 'bridge'}), 'hip_thrust', var='barbell-hip-thrust', sub=HT('Auf den Rücken legen, Knie gebeugt, Füße flach am Boden, Arme neben dem Körper.', 'Lie on your back, knees bent, feet flat, arms by your sides.', 'Mit einer Kurzhantel auf der Hüfte wird es schwerer.', 'A dumbbell on your hips makes it harder.'))
X(GL, 'single-leg-glute-bridge', 'Glute Bridge einbeinig', 'Single-Leg Glute Bridge', ['Einbeiniges Beckenheben'], 'strength', 'compound', 'hinge', ['glutes'], ['hamstrings'], ['none'], 1, 'reps', 3, [10, 15], ('bridge', {'style': 'bridge', 'single': True}), 'hip_thrust', uni=True, var='glute-bridge', sub=HT('Auf den Rücken legen, ein Fuß flach am Boden, das andere Bein gestreckt in der Luft.', 'Lie on your back with one foot flat and the other leg straight in the air.', 'Becken bleibt waagerecht.', 'Keep your pelvis level.'))
KG = lambda d, e: dict(setup_de=d, setup_en=e)
X(GL, 'cable-glute-kickback', 'Kabel-Kickback', 'Cable Glute Kickback', ['Kabel Kickback', 'Glute Kickback'], 'strength', 'isolation', 'hinge', ['glutes'], ['hamstrings'], ['cable'], 1, 'weight_reps', 3, [12, 15], ('hip_machine', {'pos': 'cable_abduction'}), 'kickback_glute', uni=True, sub=KG('Fußmanschette am unteren Kabel befestigen, zum Kabel schauen, leicht vorneigen und festhalten.', 'Attach an ankle strap to the low cable, face the machine, lean forward slightly and hold on.'))
X(GL, 'machine-glute-kickback', 'Glute-Kickback Maschine', 'Machine Glute Kickback', ['Glute Maschine', 'Kickback Maschine'], 'strength', 'isolation', 'hinge', ['glutes'], ['hamstrings'], ['machine'], 1, 'weight_reps', 3, [12, 15], ('hyperextension', {'style': 'reverse'}), 'kickback_glute', uni=True, var='cable-glute-kickback', sub=KG('Unterarme und ein Knie auf die Polster, Fuß des Arbeitsbeins an die Platte.', 'Forearms and one knee on the pads, working foot against the plate.'))
AB = lambda sd, se, md, me, td, te: dict(setup_de=sd, setup_en=se, move_de=md, move_en=me, tip_de=td, tip_en=te)
X(GL, 'hip-abduction-machine', 'Abduktoren-Maschine', 'Hip Abduction Machine', ['Abduktoren', 'Abduktion', 'Hip Abductor'], 'strength', 'isolation', 'static', ['abductors', 'glutes'], [], ['machine'], 1, 'weight_reps', 3, [12, 20], ('hip_machine', {'pos': 'abductor_machine'}), 'abductor', sub=AB('In die Maschine setzen, Polster außen an den Knien.', 'Sit in the machine with the pads on the outside of your knees.', 'Beine kraftvoll nach außen drücken.', 'Push your legs out powerfully.', 'Leicht nach vorn lehnen betont das Gesäß stärker.', 'Leaning forward slightly emphasizes the glutes more.'))
X(GL, 'hip-adduction-machine', 'Adduktoren-Maschine', 'Hip Adduction Machine', ['Adduktoren', 'Adduktion', 'Hip Adductor'], 'strength', 'isolation', 'static', ['adductors'], [], ['machine'], 1, 'weight_reps', 3, [12, 20], ('hip_machine', {'pos': 'adductor_machine'}), 'abductor', var='hip-abduction-machine', sub=AB('In die Maschine setzen, Polster innen an den Knien, Beine geöffnet.', 'Sit in the machine with the pads on the inside of your knees, legs open.', 'Beine kraftvoll zusammendrücken.', 'Squeeze your legs together powerfully.', 'Nur so weit öffnen, wie es angenehm dehnt.', 'Only open as far as the stretch feels comfortable.'))
X(GL, 'standing-cable-hip-abduction', 'Kabel-Abduktion stehend', 'Standing Cable Hip Abduction', ['Kabel Abduktion', 'Cable Abduction'], 'strength', 'isolation', 'static', ['abductors', 'glutes'], [], ['cable'], 1, 'weight_reps', 3, [12, 15], ('hip_machine', {'pos': 'cable_abduction'}), 'abductor', uni=True, var='hip-abduction-machine', sub=AB('Fußmanschette am äußeren Bein, seitlich zum unteren Kabel stehen und festhalten.', 'Ankle strap on the outside leg, stand side-on to the low cable and hold on.', 'Bein gestreckt seitlich vom Körper weg führen.', 'Move your straight leg out to the side.', 'Oberkörper bleibt aufrecht.', 'Keep your torso upright.'))
X(GL, 'frog-pump', 'Frog Pump', 'Frog Pump', ['Frog Pumps', 'Froschbrücke'], 'strength', 'isolation', 'hinge', ['glutes'], ['adductors'], ['none'], 1, 'reps', 3, [20, 30], ('bridge', {'style': 'frog'}), 'hip_thrust', var='glute-bridge', sub=HT('Auf den Rücken legen, Fußsohlen aneinander, Knie nach außen fallen lassen.', 'Lie on your back with the soles of your feet together, knees falling out.', 'Hohe Wiederholungszahlen, kurze Pausen.', 'High reps, short rest.'))
BG = lambda sd, se, md, me: dict(setup_de=sd, setup_en=se, move_de=md, move_en=me)
X(GL, 'banded-clamshell', 'Clamshells (Band)', 'Banded Clamshell', ['Clamshell', 'Muschel', 'Clam Shells'], 'strength', 'isolation', 'rotation', ['glutes', 'abductors'], [], ['resistance_band'], 1, 'reps', 3, [15, 20], ('hip_machine', {'pos': 'clamshell'}), 'band_glute', uni=True, sub=BG('Auf die Seite legen, Band über den Knien, Hüfte und Knie etwa 45° gebeugt, Füße zusammen.', 'Lie on your side with a band above your knees, hips and knees bent about 45°, feet together.', 'Oberes Knie öffnen, die Füße bleiben zusammen.', 'Open your top knee while your feet stay together.'))
X(GL, 'banded-monster-walk', 'Monster Walk (Band)', 'Banded Monster Walk', ['Monster Walk', 'Band Walk', 'Lateral Band Walk'], 'strength', 'isolation', 'static', ['glutes', 'abductors'], ['quads'], ['resistance_band'], 1, 'reps', 3, [10, 20], ('hip_machine', {'pos': 'monster_walk'}), 'band_glute', sub=BG('Band über den Knien oder um die Fußgelenke, leichte Kniebeugeposition.', 'Band above your knees or around your ankles, slight squat position.', 'Kleine Schritte diagonal nach vorn oder seitlich gehen.', 'Take small steps diagonally forward or sideways.'))
X(GL, 'cable-pull-through', 'Cable Pull-Through', 'Cable Pull-Through', ['Pull Through', 'Kabel Pull Through'], 'strength', 'compound', 'hinge', ['glutes', 'hamstrings'], ['lower_back'], ['cable'], 1, 'weight_reps', 3, [12, 15], ('hinge', {'style': 'pull_through'}), 'pull_through')
X(GL, 'deficit-reverse-lunge', 'Reverse Lunge mit Deficit', 'Deficit Reverse Lunge', ['Deficit Lunge', 'Erhöhter Rückwärts Ausfallschritt'], 'strength', 'compound', 'squat', ['glutes', 'quads'], ['hamstrings', 'adductors'], ['dumbbell', 'box'], 2, 'weight_reps', 3, [8, 12], ('lunge', {'style': 'deficit', 'prop': 'dumbbell'}), 'lunge', uni=True, var='reverse-lunge', sub=LU('Auf eine niedrige Erhöhung (5–10 cm) stellen, Kurzhanteln in den Händen.', 'Stand on a low platform (5–10 cm) holding dumbbells.', 'Einen großen Schritt nach hinten von der Erhöhung herunter machen.', 'Take a big step back off the platform.', 'Über das vordere Bein zurück auf die Erhöhung drücken.', 'Drive back up onto the platform through the front leg.'))

# ============================== WADEN ==============================
T('calf_raise',
  ['{setup_de}',
   'Fersen so tief wie möglich absenken, bis du eine Dehnung in der Wade spürst.',
   'Auf die Fußballen hochdrücken, so hoch es geht.',
   'Oben eine Sekunde halten.',
   'Langsam wieder absenken.'],
  ['{setup_en}',
   'Lower your heels as far as possible until you feel a calf stretch.',
   'Push up onto the balls of your feet as high as you can.',
   'Hold for one second at the top.',
   'Lower slowly.'],
  ['Wippen ohne Pause.', 'Nur halber Bewegungsweg.', 'Knie beugen und mitdrücken.'],
  ['Bouncing without a pause.', 'Only half range of motion.', 'Bending the knees to help.'],
  ['{tip_de}'], ['{tip_en}'])
T('tibialis',
  ['Mit dem Rücken an eine Wand lehnen, Füße etwa 30 cm vor der Wand.',
   'Beine gestreckt, Fersen am Boden.',
   'Zehen so weit wie möglich Richtung Schienbein ziehen.',
   'Kurz halten und langsam absenken.'],
  ['Lean your back against a wall with your feet about 30 cm in front of it.',
   'Legs straight, heels on the floor.',
   'Pull your toes up toward your shins as far as you can.',
   'Hold briefly and lower slowly.'],
  ['Zu nah an der Wand, dann ist es zu leicht.', 'Schnelles Wippen.'],
  ['Standing too close to the wall, which makes it too easy.', 'Fast bouncing.'],
  ['Stärkt das Schienbein und kann bei Lauf-Schienbeinschmerzen helfen.'], ['Strengthens the shin and can help runners with shin pain.'])

CA = 'calves'
CR = lambda d, e, td='Langsame Wiederholungen mit Pause oben und unten wirken am besten.', te='Slow reps with a pause at top and bottom work best.': dict(setup_de=d, setup_en=e, tip_de=td, tip_en=te)
X(CA, 'standing-calf-raise-machine', 'Wadenheben stehend (Maschine)', 'Standing Calf Raise Machine', ['Wadenheben', 'Calf Raise', 'Wadenheben stehend'], 'strength', 'isolation', 'push', ['calves'], [], ['machine'], 1, 'weight_reps', 4, [10, 15], ('calf_raise', {'pos': 'machine'}), 'calf_raise', sub=CR('Schultern unter die Polster, Fußballen auf die Kante, Beine fast gestreckt.', 'Shoulders under the pads, balls of your feet on the edge, legs almost straight.'))
X(CA, 'seated-calf-raise', 'Wadenheben sitzend', 'Seated Calf Raise', ['Sitzendes Wadenheben'], 'strength', 'isolation', 'push', ['calves'], [], ['machine'], 1, 'weight_reps', 4, [12, 20], ('calf_raise', {'pos': 'seated'}), 'calf_raise', var='standing-calf-raise-machine', sub=CR('Hinsetzen, Polster auf den Knien, Fußballen auf der Kante.', 'Sit with the pad on your knees and the balls of your feet on the edge.', 'Mit gebeugtem Knie arbeitet vor allem der tiefe Wadenmuskel.', 'With bent knees the deeper calf muscle does most of the work.'))
X(CA, 'leg-press-calf-raise', 'Wadenheben an der Beinpresse', 'Leg Press Calf Raise', ['Beinpresse Wadenheben'], 'strength', 'isolation', 'push', ['calves'], [], ['machine'], 1, 'weight_reps', 4, [12, 20], ('calf_raise', {'pos': 'leg_press'}), 'calf_raise', var='standing-calf-raise-machine', sub=CR('In die Beinpresse setzen, nur die Fußballen auf den unteren Rand der Plattform.', 'Sit in the leg press with only the balls of your feet on the bottom edge of the platform.', 'Sicherung eingehängt lassen, falls du abrutschst.', 'Keep the safety engaged in case your feet slip.'))
X(CA, 'single-leg-dumbbell-calf-raise', 'Wadenheben einbeinig (Kurzhantel)', 'Single-Leg Dumbbell Calf Raise', ['Einbeiniges Wadenheben'], 'strength', 'isolation', 'push', ['calves'], [], ['dumbbell'], 1, 'weight_reps', 3, [10, 15], ('calf_raise', {'pos': 'single'}), 'calf_raise', uni=True, var='standing-calf-raise-machine', sub=CR('Auf einer Stufe einbeinig stehen, Kurzhantel in der Hand der gleichen Seite, mit der anderen Hand festhalten.', 'Stand on one leg on a step, dumbbell in the same-side hand, hold on with the other hand.'))
X(CA, 'smith-machine-calf-raise', 'Smith-Wadenheben', 'Smith Machine Calf Raise', ['Multipresse Wadenheben'], 'strength', 'isolation', 'push', ['calves'], [], ['smith_machine'], 1, 'weight_reps', 4, [10, 15], ('calf_raise', {'pos': 'smith'}), 'calf_raise', var='standing-calf-raise-machine', sub=CR('Stange der Multipresse auf den oberen Rücken, Fußballen auf eine Scheibe oder Stufe.', 'Smith bar on your upper back, balls of your feet on a plate or step.'))
X(CA, 'tibialis-raise', 'Tibialis Raise', 'Tibialis Raise', ['Schienbeinheben', 'Tib Raise'], 'strength', 'isolation', 'pull', ['calves'], [], ['none'], 1, 'reps', 3, [15, 25], ('calf_raise', {'pos': 'tibialis'}), 'tibialis')
