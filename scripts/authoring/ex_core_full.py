from ex_core import X, T

# ============================== CORE ==============================
def simple(key, de, en, mde, men, tde, ten, br='core'):
    T(key, de, en, mde, men, tde, ten, br)

simple('plank',
  ['Unterarme schulterbreit auf den Boden, Ellbogen unter den Schultern.',
   'Beine nach hinten strecken, auf die Zehen stellen.',
   'Körper von Kopf bis Ferse gerade, Bauch und Gesäß fest.',
   'Blick zum Boden, Nacken lang.',
   'Position halten.'],
  ['Place your forearms shoulder-width on the floor, elbows under your shoulders.',
   'Extend your legs back and rise onto your toes.',
   'Keep a straight line from head to heels, abs and glutes tight.',
   'Look at the floor, neck long.',
   'Hold the position.'],
  ['Hüfte hängt durch.', 'Gesäß ragt nach oben.', 'Luft anhalten.'],
  ['Sagging hips.', 'Hips piked up.', 'Holding your breath.'],
  ['Lieber kürzer mit perfekter Spannung als lang und durchhängend.'], ['Better short with perfect tension than long and sagging.'], 'hold')
simple('side_plank',
  ['Auf die Seite legen, Ellbogen unter der Schulter.',
   '{legs_de}',
   'Hüfte anheben, bis der Körper eine gerade Linie bildet.',
   'Obere Hand auf die Hüfte oder nach oben strecken.',
   'Position halten, dann Seite wechseln.'],
  ['Lie on your side with your elbow under your shoulder.',
   '{legs_en}',
   'Lift your hips until your body forms a straight line.',
   'Put your top hand on your hip or reach it up.',
   'Hold, then switch sides.'],
  ['Hüfte sinkt ab.', 'Oberkörper kippt nach vorn.'],
  ['Hips dropping.', 'Torso rolling forward.'],
  ['Mit gebeugten Knien wird es leichter.'], ['Bending your knees makes it easier.'], 'hold')
simple('crunch',
  ['{setup_de}',
   'Hände leicht an die Schläfen oder vor die Brust.',
   'Schultern und oberen Rücken durch Einrollen vom Boden lösen.',
   'Oben kurz den Bauch anspannen.',
   'Langsam zurückrollen.'],
  ['{setup_en}',
   'Hands lightly at your temples or across your chest.',
   'Curl your shoulders and upper back off the floor.',
   'Squeeze your abs briefly at the top.',
   'Roll back down slowly.'],
  ['Am Kopf ziehen.', 'Mit Schwung hochkommen.'],
  ['Pulling on your head.', 'Using momentum to come up.'],
  ['Stell dir vor, du bringst die unteren Rippen Richtung Becken.'], ['Imagine bringing your lower ribs toward your pelvis.'])
simple('cable_crunch',
  ['Vor das obere Kabel knien, Seil hinter dem Kopf oder an den Schläfen halten.',
   'Hüfte bleibt über den Knien, sie bewegt sich nicht.',
   'Oberkörper einrollen und die Ellbogen Richtung Knie ziehen.',
   'Unten kurz halten.',
   'Langsam aufrollen.'],
  ['Kneel in front of the high cable and hold the rope behind your head or at your temples.',
   'Keep your hips over your knees, they do not move.',
   'Curl your torso down and pull your elbows toward your knees.',
   'Hold briefly at the bottom.',
   'Uncurl slowly.'],
  ['Hüfte setzt sich auf die Fersen, dann ziehen die Arme.', 'Rücken bleibt gerade statt sich einzurollen.'],
  ['Sitting back onto your heels so the arms pull.', 'Keeping the back straight instead of curling.'],
  ['Die Wirbelsäule rollt sich ein, die Hüfte bleibt ruhig.'], ['Your spine curls, your hips stay still.'])
simple('leg_raise',
  ['{setup_de}',
   'Bauch anspannen, unteren Rücken stabil halten.',
   '{move_de}',
   'Oben kurz halten.',
   'Langsam und kontrolliert absenken.'],
  ['{setup_en}',
   'Brace your abs, keep your lower back stable.',
   '{move_en}',
   'Hold briefly at the top.',
   'Lower slowly and under control.'],
  ['Mit Schwung arbeiten.', 'Hohlkreuz beim Absenken.'],
  ['Swinging.', 'Arching the lower back while lowering.'],
  ['{tip_de}'], ['{tip_en}'])
simple('ab_wheel',
  ['Auf den Knien, Ab Wheel unter den Schultern greifen.',
   'Bauch und Gesäß anspannen, Rücken leicht rund.',
   'Rad langsam nach vorn rollen, so weit du die Spannung halten kannst.',
   'Mit dem Bauch zurück zur Ausgangsposition ziehen.'],
  ['Kneel and hold the ab wheel under your shoulders.',
   'Brace your abs and glutes, back slightly rounded.',
   'Roll the wheel forward slowly as far as you can keep tension.',
   'Pull back to the start using your abs.'],
  ['Hohlkreuz in der gestreckten Position.', 'Zu weit rollen.'],
  ['Arching the lower back when extended.', 'Rolling out too far.'],
  ['Gegen eine Wand rollen begrenzt die Strecke beim Lernen.'], ['Rolling toward a wall limits the distance while learning.'])
simple('dead_bug',
  ['Auf den Rücken legen, Arme senkrecht nach oben, Hüfte und Knie 90° gebeugt.',
   'Unteren Rücken flach in den Boden drücken.',
   'Gegenüberliegenden Arm und Bein langsam strecken und absenken.',
   'Kurz über dem Boden halten.',
   'Zurück zur Mitte und Seite wechseln.'],
  ['Lie on your back, arms straight up, hips and knees bent 90°.',
   'Press your lower back flat into the floor.',
   'Slowly extend and lower the opposite arm and leg.',
   'Hold just above the floor.',
   'Return to the middle and switch sides.'],
  ['Unterer Rücken hebt ab.', 'Zu schnell.'],
  ['Lower back lifting off.', 'Going too fast.'],
  ['Langsam ausatmen, während Arm und Bein gestreckt werden.'], ['Exhale slowly as arm and leg extend.'])
simple('bird_dog',
  ['Vierfüßlerstand: Hände unter den Schultern, Knie unter der Hüfte.',
   'Rücken gerade, Bauch leicht angespannt.',
   'Gegenüberliegenden Arm und Bein strecken, bis sie mit dem Rücken eine Linie bilden.',
   'Zwei Sekunden halten.',
   'Zurück und Seite wechseln.'],
  ['Get on all fours: hands under shoulders, knees under hips.',
   'Back flat, abs lightly braced.',
   'Extend the opposite arm and leg until they line up with your back.',
   'Hold for two seconds.',
   'Return and switch sides.'],
  ['Hüfte dreht sich auf.', 'Hohlkreuz durch zu hohes Bein.'],
  ['Hip rotating open.', 'Arching from lifting the leg too high.'],
  ['Stell dir ein Glas Wasser auf dem unteren Rücken vor.'], ['Imagine a glass of water on your lower back.'])
simple('hollow',
  ['Auf den Rücken legen, Arme über den Kopf strecken.',
   'Unteren Rücken fest in den Boden drücken.',
   'Schultern und gestreckte Beine leicht vom Boden abheben.',
   'Körper bildet eine flache Banane.',
   'Position halten.'],
  ['Lie on your back with your arms overhead.',
   'Press your lower back firmly into the floor.',
   'Lift your shoulders and straight legs slightly off the floor.',
   'Your body forms a shallow banana shape.',
   'Hold the position.'],
  ['Unterer Rücken hebt ab.', 'Beine zu hoch, dann ist es zu leicht.'],
  ['Lower back lifting.', 'Legs too high, which makes it too easy.'],
  ['Arme an den Körper legen, um es leichter zu machen.'], ['Bring your arms to your sides to make it easier.'], 'hold')
simple('russian_twist',
  ['Hinsetzen, Knie gebeugt, Oberkörper leicht zurückgelehnt.',
   'Füße am Boden oder für mehr Schwierigkeit anheben.',
   'Gewicht oder Hände vor der Brust halten.',
   'Oberkörper abwechselnd nach links und rechts drehen.',
   'Der Rücken bleibt lang.'],
  ['Sit down with knees bent and torso leaning back slightly.',
   'Keep your feet on the floor or lift them for more difficulty.',
   'Hold a weight or your hands in front of your chest.',
   'Rotate your torso to the left and right alternately.',
   'Keep your back long.'],
  ['Nur die Arme bewegen sich.', 'Runder Rücken.'],
  ['Only moving the arms.', 'Rounded back.'],
  ['Der Brustkorb dreht sich, nicht nur die Hände.'], ['Your ribcage rotates, not just your hands.'])
simple('pallof',
  ['Seitlich zum Kabel auf Brusthöhe stehen, Griff mit beiden Händen vor der Brust.',
   'Füße schulterbreit, Knie leicht gebeugt, Rumpf fest.',
   'Griff gerade nach vorn drücken, ohne dass dich das Kabel dreht.',
   'Zwei Sekunden halten.',
   'Zurück zur Brust.'],
  ['Stand side-on to a chest-height cable, handle in both hands at your chest.',
   'Feet shoulder-width, knees soft, core braced.',
   'Press the handle straight out without letting the cable rotate you.',
   'Hold for two seconds.',
   'Return to your chest.'],
  ['Oberkörper dreht sich zum Kabel.', 'Zu schweres Gewicht.'],
  ['Torso rotating toward the cable.', 'Too much weight.'],
  ['Anti-Rotation: Die Kunst ist, sich nicht zu bewegen.'], ['Anti-rotation: the skill is not moving.'])
simple('woodchop',
  ['Seitlich zum Kabel stehen, Griff {start_de} mit beiden Händen fassen.',
   'Füße etwas breiter als schulterbreit, Arme fast gestreckt.',
   'Griff diagonal {end_de} ziehen, dabei Rumpf und Hüfte mitdrehen.',
   'Hinterer Fuß dreht sich auf dem Ballen mit.',
   'Kontrolliert zurück.'],
  ['Stand side-on to the cable and grab the handle {start_en} with both hands.',
   'Feet slightly wider than shoulder-width, arms almost straight.',
   'Pull the handle diagonally {end_en}, rotating your torso and hips.',
   'Pivot your back foot on the ball.',
   'Return under control.'],
  ['Ziehen nur mit den Armen.', 'Runder Rücken.'],
  ['Pulling with the arms only.', 'Rounded back.'],
  ['Die Kraft kommt aus Hüfte und Rumpf.'], ['The power comes from your hips and core.'])
simple('mountain_climber',
  ['In die hohe Liegestützposition gehen, Hände unter den Schultern.',
   'Körper gerade, Bauch fest.',
   'Ein Knie zügig Richtung Brust ziehen.',
   'Beine im Wechsel schnell tauschen.',
   'Hüfte bleibt auf Schulterhöhe.'],
  ['Get into a high plank, hands under your shoulders.',
   'Body straight, abs tight.',
   'Drive one knee quickly toward your chest.',
   'Switch legs rapidly.',
   'Keep your hips at shoulder height.'],
  ['Hüfte springt nach oben.', 'Schultern wandern hinter die Hände.'],
  ['Hips bouncing up.', 'Shoulders drifting behind the hands.'],
  ['Langsam für Rumpfkraft, schnell für Kondition.'], ['Slow for core strength, fast for conditioning.'], 'cardio')
simple('bicycle',
  ['Auf den Rücken legen, Hände leicht an den Schläfen.',
   'Schultern abheben, Beine anheben.',
   'Ein Knie zur Brust ziehen und den gegenüberliegenden Ellbogen Richtung Knie drehen.',
   'Das andere Bein streckt sich dabei.',
   'Seiten in ruhigem Tempo wechseln.'],
  ['Lie on your back, hands lightly at your temples.',
   'Lift your shoulders and legs.',
   'Pull one knee in and rotate the opposite elbow toward it.',
   'The other leg extends at the same time.',
   'Alternate sides at a steady pace.'],
  ['Am Kopf ziehen.', 'Zu schnell, ohne Drehung.'],
  ['Pulling on your head.', 'Going too fast without rotating.'],
  ['Langsam und mit echter Rotation wirkt mehr.'], ['Slow with real rotation works better.'])
simple('v_up',
  ['Gestreckt auf den Rücken legen, Arme über dem Kopf.',
   'Bauch anspannen.',
   'Oberkörper und gestreckte Beine gleichzeitig anheben.',
   'Mit den Händen Richtung Füße greifen, der Körper bildet ein V.',
   'Kontrolliert zurück in die gestreckte Lage.'],
  ['Lie flat on your back with your arms overhead.',
   'Brace your abs.',
   'Lift your torso and straight legs at the same time.',
   'Reach your hands toward your feet so your body forms a V.',
   'Lower back to the flat position under control.'],
  ['Mit Schwung aus den Armen.', 'Beine knallen auf den Boden.'],
  ['Swinging with the arms.', 'Dropping the legs onto the floor.'],
  ['Mit gebeugten Knien (Tuck-up) leichter.'], ['Easier with bent knees (tuck-up).'])
simple('dragon_flag',
  ['Auf eine Bank legen und hinter dem Kopf festhalten.',
   'Körper von den Schultern an gestreckt nach oben heben.',
   'Nur die oberen Schultern berühren die Bank.',
   'Körper als gerade Linie langsam absenken.',
   'Kurz über der Bank stoppen und wieder heben.'],
  ['Lie on a bench and hold on behind your head.',
   'Raise your body straight up from your shoulders.',
   'Only your upper shoulders touch the bench.',
   'Lower your body slowly as one straight line.',
   'Stop just above the bench and raise again.'],
  ['Hüfte knickt ein.', 'Absenken ohne Kontrolle.'],
  ['Bending at the hips.', 'Lowering without control.'],
  ['Zum Lernen nur die negative Phase üben.'], ['Practice only the lowering phase to learn it.'])
simple('l_sit',
  ['Auf Parallettes, Barren oder den Boden stützen, Arme gestreckt.',
   'Schultern nach unten drücken.',
   'Gestreckte Beine anheben, bis sie waagerecht sind.',
   'Position halten.'],
  ['Support yourself on parallettes, bars or the floor with straight arms.',
   'Push your shoulders down.',
   'Raise your straight legs until horizontal.',
   'Hold the position.'],
  ['Schultern sinken zu den Ohren.', 'Knie beugen sich.'],
  ['Shoulders sinking to the ears.', 'Knees bending.'],
  ['Mit gebeugten Knien (Tuck) beginnen.'], ['Start with bent knees (tuck).'], 'hold')
simple('situp',
  ['{setup_de}',
   'Hände vor der Brust kreuzen oder an die Schläfen.',
   'Oberkörper komplett aufrichten, bis er aufrecht ist.',
   'Langsam Wirbel für Wirbel zurückrollen.'],
  ['{setup_en}',
   'Cross your hands over your chest or put them at your temples.',
   'Sit all the way up until your torso is upright.',
   'Roll back down slowly one vertebra at a time.'],
  ['Am Kopf ziehen.', 'Fallenlassen beim Zurückgehen.'],
  ['Pulling on your head.', 'Dropping back down.'],
  ['Die Hüftbeuger arbeiten stark mit, das ist normal.'], ['Your hip flexors work hard too, that is normal.'])
simple('copenhagen',
  ['Seitlich neben eine Bank legen, Ellbogen unter der Schulter.',
   'Oberes Bein mit der Innenseite des Knies oder Fußes auf die Bank legen.',
   'Hüfte anheben, bis der Körper gerade ist, das untere Bein hängt frei oder kommt zur Bank.',
   'Position halten, dann Seite wechseln.'],
  ['Lie on your side next to a bench, elbow under your shoulder.',
   'Rest your top leg on the bench by the inside of the knee or foot.',
   'Lift your hips until your body is straight, the bottom leg hangs free or joins the bench.',
   'Hold, then switch sides.'],
  ['Hüfte sinkt ab.', 'Zu lange Hebel zu früh.'],
  ['Hips dropping.', 'Using the long lever too early.'],
  ['Knie auf der Bank ist leichter als der Fuß.'], ['Knee on the bench is easier than the foot.'], 'hold')
simple('suitcase',
  ['Eine schwere Kurzhantel oder Kettlebell in eine Hand nehmen.',
   'Aufrecht stehen, Schultern gerade, nicht zur Gewichtsseite kippen.',
   'Mit ruhigen Schritten geradeaus gehen.',
   'Nach der Strecke Hand wechseln.'],
  ['Hold one heavy dumbbell or kettlebell in one hand.',
   'Stand tall, shoulders level, do not lean toward the weight.',
   'Walk forward with steady steps.',
   'Switch hands after the distance.'],
  ['Oberkörper neigt sich zur Seite.', 'Schulter zieht hoch.'],
  ['Leaning to one side.', 'Shrugging the shoulder.'],
  ['Trainiert besonders die seitliche Bauchmuskulatur.'], ['Especially trains the obliques.'], 'hold')
simple('stir_pot',
  ['Unterarme auf einen Gymnastikball, Füße hinten, Körper gerade wie in der Plank.',
   'Bauch und Gesäß fest anspannen.',
   'Mit den Unterarmen kleine Kreise auf dem Ball beschreiben.',
   'Nach einigen Kreisen die Richtung wechseln.'],
  ['Forearms on a stability ball, feet back, body straight like a plank.',
   'Brace your abs and glutes hard.',
   'Make small circles on the ball with your forearms.',
   'Switch direction after a few circles.'],
  ['Hüfte hängt durch.', 'Zu große Kreise.'],
  ['Sagging hips.', 'Circles too big.'],
  ['Kleine Kreise reichen, die Spannung ist enorm.'], ['Small circles are enough, the tension is huge.'], 'hold')

CO = 'core'
X(CO, 'plank', 'Plank', 'Plank', ['Plank', 'Unterarmstütz', 'Planke'], 'strength', 'compound', 'static', ['abs'], ['obliques', 'front_delts', 'glutes'], ['none'], 1, 'time', 3, None, ('plank_hold', {'pos': 'plank'}), 'plank')
X(CO, 'side-plank', 'Seitstütz (Side Plank)', 'Side Plank', ['Side Plank', 'Seitstütz', 'Seitliche Planke'], 'strength', 'compound', 'static', ['obliques'], ['abs', 'abductors'], ['none'], 1, 'time', 3, None, ('plank_hold', {'pos': 'side_plank'}), 'side_plank', uni=True, var='plank', sub=dict(legs_de='Beine gestreckt übereinander legen.', legs_en='Stack your straight legs.'))
X(CO, 'crunch', 'Crunch', 'Crunch', ['Crunches', 'Bauchpressen', 'Crunch'], 'strength', 'isolation', 'static', ['abs'], [], ['none'], 1, 'reps', 3, [12, 20], ('crunch', {'pos': 'crunch'}), 'crunch', sub=dict(setup_de='Auf den Rücken legen, Knie gebeugt, Füße flach am Boden.', setup_en='Lie on your back, knees bent, feet flat.'))
X(CO, 'kneeling-cable-crunch', 'Kabel-Crunch (kniend)', 'Kneeling Cable Crunch', ['Kabel Crunch', 'Cable Crunch'], 'strength', 'isolation', 'static', ['abs'], ['obliques'], ['cable'], 1, 'weight_reps', 3, [10, 15], ('crunch', {'pos': 'cable'}), 'cable_crunch', var='crunch')
LRF = lambda sd, se, md, me, td, te: dict(setup_de=sd, setup_en=se, move_de=md, move_en=me, tip_de=td, tip_en=te)
X(CO, 'reverse-crunch', 'Reverse Crunch', 'Reverse Crunch', ['Umgekehrter Crunch'], 'strength', 'isolation', 'static', ['abs'], ['hip_flexors'], ['none'], 1, 'reps', 3, [12, 15], ('crunch', {'pos': 'reverse_crunch'}), 'leg_raise', sub=LRF('Auf den Rücken legen, Hüfte und Knie 90° gebeugt, Arme neben dem Körper.', 'Lie on your back, hips and knees bent 90°, arms by your sides.', 'Becken einrollen und vom Boden heben, Knie Richtung Brust.', 'Curl your pelvis up off the floor, knees toward your chest.', 'Kleine Bewegung, aber ohne Schwung.', 'Small movement, but no momentum.'))
X(CO, 'hanging-leg-raise', 'Hängendes Beinheben', 'Hanging Leg Raise', ['Beinheben hängend', 'Hanging Leg Raise'], 'calisthenics', 'compound', 'static', ['abs', 'hip_flexors'], ['forearms', 'obliques'], ['pullup_bar'], 2, 'reps', 3, [8, 12], ('crunch', {'pos': 'hanging_leg'}), 'leg_raise', sub=LRF('An eine Klimmzugstange hängen, Schultern aktiv.', 'Hang from a pull-up bar with active shoulders.', 'Gestreckte Beine bis mindestens waagerecht heben, Becken leicht einrollen.', 'Raise your straight legs to at least horizontal, curling your pelvis slightly.', 'Pendeln vermeiden: kurz zur Ruhe kommen vor jeder Wiederholung.', 'Avoid swinging: settle briefly before each rep.'))
X(CO, 'hanging-knee-raise', 'Hängendes Knieheben', 'Hanging Knee Raise', ['Knieheben hängend', 'Hanging Knee Raise'], 'calisthenics', 'compound', 'static', ['abs', 'hip_flexors'], ['forearms'], ['pullup_bar'], 1, 'reps', 3, [10, 15], ('crunch', {'pos': 'hanging_knee'}), 'leg_raise', var='hanging-leg-raise', sub=LRF('An eine Klimmzugstange hängen, Schultern aktiv.', 'Hang from a pull-up bar with active shoulders.', 'Knie zur Brust ziehen und das Becken einrollen.', 'Pull your knees to your chest and curl your pelvis.', 'Die Vorstufe zum gestreckten Beinheben.', 'The step before straight-leg raises.'))
X(CO, 'lying-leg-raise', 'Beinheben liegend', 'Lying Leg Raise', ['Beinheben', 'Leg Raise'], 'strength', 'isolation', 'static', ['abs', 'hip_flexors'], [], ['none'], 1, 'reps', 3, [10, 15], ('crunch', {'pos': 'lying_leg_raise'}), 'leg_raise', var='hanging-leg-raise', sub=LRF('Auf den Rücken legen, Hände unter das Gesäß oder neben den Körper.', 'Lie on your back with your hands under your glutes or by your sides.', 'Gestreckte Beine bis senkrecht heben, der untere Rücken bleibt am Boden.', 'Raise your straight legs to vertical while your lower back stays down.', 'Nur so tief absenken, wie der Rücken am Boden bleibt.', 'Only lower as far as your back stays down.'))
X(CO, 'captains-chair-knee-raise', "Captain's Chair Knee Raise", "Captain's Chair Knee Raise", ['Knieheben am Dipständer', 'Captains Chair'], 'strength', 'compound', 'static', ['abs', 'hip_flexors'], [], ['dip_bars'], 1, 'reps', 3, [10, 15], ('crunch', {'pos': 'captains'}), 'leg_raise', var='hanging-knee-raise', sub=LRF('Unterarme auf die Polster, Rücken an die Lehne, Beine hängen.', 'Forearms on the pads, back against the backrest, legs hanging.', 'Knie zur Brust ziehen, Becken leicht einrollen.', 'Pull your knees to your chest and curl your pelvis slightly.', 'Rücken bleibt an der Lehne.', 'Keep your back on the backrest.'))
X(CO, 'ab-wheel-rollout', 'Ab Wheel Rollout', 'Ab Wheel Rollout', ['Bauchroller', 'Ab Roller', 'Rollout'], 'strength', 'compound', 'static', ['abs'], ['lats', 'obliques'], ['none'], 2, 'reps', 3, [6, 12], ('crunch', {'pos': 'ab_wheel'}), 'ab_wheel')
X(CO, 'dead-bug', 'Dead Bug', 'Dead Bug', ['Toter Käfer', 'Deadbug'], 'strength', 'compound', 'static', ['abs'], ['hip_flexors'], ['none'], 1, 'reps', 3, [8, 12], ('plank_hold', {'pos': 'dead_bug'}), 'dead_bug')
X(CO, 'bird-dog', 'Bird Dog', 'Bird Dog', ['Vierfüßlerstand diagonal', 'Birddog'], 'strength', 'compound', 'static', ['lower_back', 'glutes'], ['abs', 'rear_delts'], ['none'], 1, 'reps', 3, [8, 12], ('plank_hold', {'pos': 'bird_dog'}), 'bird_dog')
X(CO, 'hollow-hold', 'Hollow Hold', 'Hollow Hold', ['Hollow Body', 'Schiffchen'], 'calisthenics', 'compound', 'static', ['abs'], ['hip_flexors'], ['none'], 2, 'time', 3, None, ('plank_hold', {'pos': 'hollow'}), 'hollow')
X(CO, 'russian-twist', 'Russian Twist', 'Russian Twist', ['Russischer Twist', 'Russian Twists'], 'strength', 'isolation', 'rotation', ['obliques'], ['abs'], ['medicine_ball'], 1, 'reps', 3, [16, 24], ('crunch', {'pos': 'russian_twist'}), 'russian_twist')
X(CO, 'pallof-press', 'Pallof Press', 'Pallof Press', ['Pallof Drücken', 'Anti-Rotation Press'], 'strength', 'compound', 'static', ['obliques', 'abs'], ['glutes'], ['cable'], 1, 'weight_reps', 3, [8, 12], ('plank_hold', {'pos': 'pallof'}), 'pallof', uni=True)
WC = lambda sd, se, ed, ee: dict(start_de=sd, start_en=se, end_de=ed, end_en=ee)
X(CO, 'cable-woodchopper-high-to-low', 'Woodchopper Kabel (hoch → tief)', 'Cable Woodchopper (High to Low)', ['Holzhacker', 'Woodchopper', 'Wood Chop'], 'strength', 'compound', 'rotation', ['obliques'], ['abs', 'front_delts'], ['cable'], 1, 'weight_reps', 3, [10, 12], ('rotation', {'pos': 'woodchop_high'}), 'woodchop', uni=True, sub=WC('oben über der Schulter', 'high above your shoulder', 'nach unten zur gegenüberliegenden Hüfte', 'down to the opposite hip'))
X(CO, 'cable-woodchopper-low-to-high', 'Woodchopper Kabel (tief → hoch)', 'Cable Woodchopper (Low to High)', ['Holzhacker von unten', 'Low to High Chop'], 'strength', 'compound', 'rotation', ['obliques'], ['abs', 'front_delts', 'glutes'], ['cable'], 1, 'weight_reps', 3, [10, 12], ('rotation', {'pos': 'woodchop_low'}), 'woodchop', uni=True, var='cable-woodchopper-high-to-low', sub=WC('unten neben dem Knie', 'low next to your knee', 'nach oben über die gegenüberliegende Schulter', 'up past the opposite shoulder'))
X(CO, 'mountain-climber', 'Mountain Climbers', 'Mountain Climber', ['Bergsteiger', 'Mountain Climbers'], 'cardio', 'compound', 'static', ['abs', 'hip_flexors'], ['front_delts', 'quads'], ['none'], 1, 'time', 3, None, ('cardio_cycle', {'pos': 'mountain_climber'}), 'mountain_climber')
X(CO, 'bicycle-crunch', 'Bicycle Crunch', 'Bicycle Crunch', ['Fahrrad Crunch', 'Bicycle Crunches'], 'strength', 'isolation', 'rotation', ['abs', 'obliques'], ['hip_flexors'], ['none'], 1, 'reps', 3, [16, 24], ('crunch', {'pos': 'bicycle'}), 'bicycle')
X(CO, 'v-up', 'V-Ups', 'V-Up', ['V-Up', 'Klappmesser', 'Jackknife'], 'calisthenics', 'compound', 'static', ['abs'], ['hip_flexors'], ['none'], 2, 'reps', 3, [8, 15], ('crunch', {'pos': 'v_up'}), 'v_up')
X(CO, 'toes-to-bar', 'Toes to Bar', 'Toes to Bar', ['T2B', 'Füße zur Stange'], 'calisthenics', 'compound', 'static', ['abs', 'hip_flexors'], ['lats', 'forearms'], ['pullup_bar'], 3, 'reps', 3, [5, 12], ('crunch', {'pos': 'toes_to_bar'}), 'leg_raise', var='hanging-leg-raise', sub=LRF('An eine Klimmzugstange hängen, Griff schulterbreit.', 'Hang from a pull-up bar with a shoulder-width grip.', 'Gestreckte Beine bis zur Stange führen, dabei leicht gegen die Stange drücken.', 'Bring your straight legs up to the bar while pressing slightly against it.', 'Erst hängendes Beinheben sicher beherrschen.', 'Master hanging leg raises first.'))
X(CO, 'dragon-flag', 'Dragon Flag', 'Dragon Flag', ['Drachenflagge'], 'calisthenics', 'compound', 'static', ['abs'], ['obliques', 'lats'], ['bench'], 3, 'reps', 3, [3, 8], ('crunch', {'pos': 'dragon_flag'}), 'dragon_flag')
X(CO, 'l-sit', 'L-Sit', 'L-Sit', ['L Sit', 'Winkelstütz'], 'calisthenics', 'compound', 'static', ['abs', 'hip_flexors'], ['triceps', 'quads'], ['dip_bars'], 3, 'time', 3, None, ('plank_hold', {'pos': 'l_sit'}), 'l_sit')
SU = lambda d, e: dict(setup_de=d, setup_en=e)
X(CO, 'sit-up', 'Sit-up', 'Sit-up', ['Situps', 'Aufrichter'], 'strength', 'compound', 'static', ['abs', 'hip_flexors'], [], ['none'], 1, 'reps', 3, [10, 20], ('crunch', {'pos': 'situp'}), 'situp', var='crunch', sub=SU('Auf den Rücken legen, Knie gebeugt, Füße flach oder unter einem Halt fixiert.', 'Lie on your back, knees bent, feet flat or hooked under something.'))
X(CO, 'decline-sit-up', 'Decline Sit-up', 'Decline Sit-up', ['Negativ Sit-up', 'Schrägbank Sit-up'], 'strength', 'compound', 'static', ['abs', 'hip_flexors'], [], ['bench'], 2, 'reps', 3, [8, 15], ('crunch', {'pos': 'decline_situp'}), 'situp', var='sit-up', sub=SU('Auf die Negativbank legen, Füße unter den Polstern fixieren.', 'Lie on the decline bench with your feet hooked under the pads.'))
X(CO, 'copenhagen-plank', 'Copenhagen Plank', 'Copenhagen Plank', ['Copenhagen Adduktoren Stütz'], 'strength', 'compound', 'static', ['adductors', 'obliques'], ['abs'], ['bench'], 2, 'time', 3, None, ('plank_hold', {'pos': 'copenhagen'}), 'copenhagen', uni=True, var='side-plank')
X(CO, 'suitcase-carry', 'Suitcase Carry', 'Suitcase Carry', ['Koffertragen', 'Einarmiges Tragen'], 'strength', 'compound', 'carry', ['obliques'], ['forearms', 'traps', 'abs'], ['dumbbell'], 1, 'weight_time', 3, None, ('carry', {'pos': 'suitcase'}), 'suitcase', uni=True, var='farmers-walk')
X(CO, 'stir-the-pot', 'Stir the Pot', 'Stir the Pot', ['Topf rühren', 'Ball Plank Kreise'], 'strength', 'compound', 'static', ['abs'], ['obliques', 'front_delts'], ['none'], 2, 'time', 3, None, ('plank_hold', {'pos': 'stir_pot'}), 'stir_pot', var='plank')

# ============================== GANZKÖRPER / OLYMPISCH / ATHLETIK ==============================
simple('clean',
  ['{start_de}',
   'Stange nah am Körper bis über die Knie ziehen, Rücken gerade.',
   'Explosiv Hüfte, Knie und Fußgelenke strecken und die Schultern hochziehen.',
   'Unter die Stange tauchen und sie mit hohen Ellbogen vorn auf den Schultern fangen.',
   'Aus der Hocke aufstehen.'],
  ['{start_en}',
   'Pull the bar close to your body past your knees with a flat back.',
   'Explosively extend your hips, knees and ankles and shrug.',
   'Drop under the bar and catch it on the front of your shoulders with high elbows.',
   'Stand up from the squat.'],
  ['Zu früh mit den Armen ziehen.', 'Stange schwingt vom Körper weg.', 'Ellbogen zu tief beim Fangen.'],
  ['Pulling with the arms too early.', 'Bar swinging away from the body.', 'Elbows too low in the catch.'],
  ['Technik mit leerer Stange lernen, am besten mit Trainer.'], ['Learn the technique with an empty bar, ideally with a coach.'], 'power')
simple('snatch',
  ['{start_de}',
   'Stange nah am Körper nach oben ziehen.',
   'Explosiv Hüfte und Beine strecken und die Schultern hochziehen.',
   'Unter die Stange tauchen und sie mit gestreckten Armen über dem Kopf in der tiefen Hocke fangen.',
   'Mit der Stange über dem Kopf aufstehen.'],
  ['{start_en}',
   'Pull the bar up close to your body.',
   'Explosively extend your hips and legs and shrug.',
   'Drop under the bar and catch it with straight arms overhead in a deep squat.',
   'Stand up with the bar overhead.'],
  ['Stange weit vom Körper.', 'Arme beugen beim Fangen.'],
  ['Bar far from the body.', 'Bending the arms in the catch.'],
  ['Die technisch anspruchsvollste Langhantelübung, mit Trainer lernen.'], ['The most technical barbell lift, learn it with a coach.'], 'power')
simple('clean_jerk',
  ['Stange wie beim Power Clean vom Boden auf die Schultern umsetzen.',
   'Aufrecht stehen, kurz sammeln.',
   'Kurz in die Knie gehen und explosiv nach oben stoßen.',
   'Unter die Stange in den Ausfallschritt springen, Arme gestreckt.',
   'Füße zusammenführen, Stange oben stabil halten.'],
  ['Clean the bar from the floor to your shoulders like a power clean.',
   'Stand tall and reset briefly.',
   'Dip at the knees and drive up explosively.',
   'Split your feet under the bar with straight arms.',
   'Bring your feet together and stabilize the bar overhead.'],
  ['Stoß nach vorn statt nach oben.', 'Zu kurzer Ausfallschritt.'],
  ['Driving forward instead of up.', 'Split stance too short.'],
  ['Beide Teile zuerst einzeln üben.'], ['Practice both parts separately first.'], 'power')
simple('thruster',
  ['{rack_de}',
   'Kontrolliert in die tiefe Kniebeuge gehen.',
   'Explosiv aufstehen und die Kraft direkt nutzen, um das Gewicht über den Kopf zu drücken.',
   'Oben Arme strecken.',
   'Gewicht zurück auf die Schultern und direkt in die nächste Kniebeuge.'],
  ['{rack_en}',
   'Lower into a deep squat under control.',
   'Stand up explosively and use that drive to press the weight overhead.',
   'Lock out your arms at the top.',
   'Bring the weight back to your shoulders and go straight into the next squat.'],
  ['Pause zwischen Kniebeuge und Drücken.', 'Ellbogen fallen ab, das Gewicht kippt nach vorn.'],
  ['Pausing between the squat and the press.', 'Elbows dropping so the weight tips forward.'],
  ['Eine flüssige Bewegung, kein Kniebeuge-plus-Drücken.'], ['One fluid movement, not a squat plus a press.'], 'power')
KS = lambda d, e: dict(top_de=d, top_en=e)
simple('kb_snatch',
  ['Kettlebell zwischen den Beinen nach hinten schwingen, eine Hand.',
   'Hüfte explosiv strecken.',
   'Kettlebell nah am Körper nach oben ziehen und am Ende die Hand durchstoßen.',
   'Kettlebell landet ruhig auf dem Unterarm, Arm gestreckt über dem Kopf.',
   'In einem Bogen zurück zwischen die Beine.'],
  ['Swing the kettlebell back between your legs with one hand.',
   'Snap your hips forward.',
   'Pull the kettlebell up close to your body and punch your hand through at the top.',
   'It lands softly on your forearm with your arm straight overhead.',
   'Bring it back between your legs in an arc.'],
  ['Kettlebell schlägt auf den Unterarm.', 'Arm zieht statt Hüfte.'],
  ['Kettlebell slamming onto the forearm.', 'Pulling with the arm instead of the hips.'],
  ['Erst Swing und Clean sicher können.'], ['Master the swing and clean first.'], 'power')
simple('kb_clean_press',
  ['Kettlebell zwischen den Beinen nach hinten schwingen, eine Hand.',
   'Hüfte strecken und die Kettlebell nah am Körper in die Rack-Position ziehen.',
   'Kettlebell ruht auf dem Unterarm, Ellbogen am Körper.',
   'Über den Kopf drücken, bis der Arm gestreckt ist.',
   'Zurück in die Rack-Position und wieder zwischen die Beine.'],
  ['Swing the kettlebell back between your legs with one hand.',
   'Extend your hips and pull it close to your body into the rack position.',
   'It rests on your forearm, elbow tight to your body.',
   'Press it overhead until your arm is straight.',
   'Return to the rack and back between your legs.'],
  ['Kettlebell schwingt weit vom Körper weg.', 'Hohlkreuz beim Drücken.'],
  ['Kettlebell swinging far from the body.', 'Arching while pressing.'],
  ['Handgelenk gerade halten.'], ['Keep your wrist straight.'], 'power')
simple('tgu',
  ['Auf dem Rücken liegen, Kettlebell mit gestrecktem Arm senkrecht über der Schulter, Bein auf derselben Seite gebeugt.',
   'Auf den gegenüberliegenden Ellbogen und dann auf die Hand hochrollen.',
   'Hüfte anheben und das gestreckte Bein unter dem Körper durch nach hinten auf das Knie führen.',
   'Aus dem Kniestand aufstehen, der Arm bleibt immer senkrecht.',
   'Alle Schritte in umgekehrter Reihenfolge zurück.'],
  ['Lie on your back with the kettlebell straight up over your shoulder, same-side leg bent.',
   'Roll up onto your opposite elbow, then onto your hand.',
   'Lift your hips and sweep the straight leg back under you onto the knee.',
   'Stand up from the half-kneeling position, the arm stays vertical.',
   'Reverse every step to return.'],
  ['Blick weicht von der Kettlebell.', 'Arm beugt sich.'],
  ['Taking your eyes off the kettlebell.', 'Bending the arm.'],
  ['Zuerst ohne Gewicht oder mit einem Schuh auf der Faust üben.'], ['Practice first without weight or with a shoe balanced on your fist.'], 'hold')
simple('burpee',
  ['Aufrecht stehen.',
   'In die Hocke gehen und die Hände vor den Füßen aufsetzen.',
   'Füße nach hinten in die Liegestützposition springen{extra_de}.',
   'Füße zurück zu den Händen springen.',
   '{finish_de}'],
  ['Stand tall.',
   'Squat down and place your hands in front of your feet.',
   'Jump your feet back into a plank{extra_en}.',
   'Jump your feet back to your hands.',
   '{finish_en}'],
  ['Hüfte hängt in der Liegestützposition durch.', 'Landung mit gestreckten Knien.'],
  ['Sagging hips in the plank.', 'Landing with straight knees.'],
  ['Tempo nur so hoch, dass die Technik sauber bleibt.'], ['Only go as fast as your technique stays clean.'], 'cardio')
simple('jump',
  ['{setup_de}',
   'Kurz in die Knie gehen und die Arme nach hinten schwingen.',
   'Explosiv abspringen und die Arme nach vorn oben reißen.',
   '{land_de}',
   '{reset_de}'],
  ['{setup_en}',
   'Dip briefly and swing your arms back.',
   'Jump explosively and drive your arms forward and up.',
   '{land_en}',
   '{reset_en}'],
  ['Harte Landung mit gestreckten Beinen.', 'Knie fallen bei der Landung nach innen.'],
  ['Hard landing with straight legs.', 'Knees caving in on landing.'],
  ['Qualität vor Menge: lieber wenige, explosive Sprünge.'], ['Quality over quantity: few explosive jumps are better.'], 'power')
simple('ball_throw',
  ['{setup_de}',
   '{move1_de}',
   '{move2_de}',
   'Ball fangen oder aufnehmen und direkt weitermachen.'],
  ['{setup_en}',
   '{move1_en}',
   '{move2_en}',
   'Catch or pick up the ball and continue right away.'],
  ['Runder Rücken beim Aufnehmen.', 'Nur aus den Armen arbeiten.'],
  ['Rounded back when picking up the ball.', 'Working with the arms only.'],
  ['Die Kraft kommt aus Beinen und Hüfte.'], ['The power comes from your legs and hips.'], 'power')
simple('sled',
  ['Griffe des Schlittens {grip_de}',
   'Körper {lean_de}',
   'Mit kräftigen, kurzen Schritten {dir_de}',
   'Rumpf fest, Rücken gerade, gleichmäßiges Tempo.'],
  ['Grab the sled handles {grip_en}',
   'Body {lean_en}',
   'Drive with powerful, short steps {dir_en}',
   'Core braced, back flat, steady pace.'],
  ['Hüfte zu hoch oder zu tief.', 'Zu lange Schritte.'],
  ['Hips too high or too low.', 'Steps too long.'],
  ['Kaum Muskelkater, da fast nur konzentrische Arbeit.'], ['Little soreness since the work is almost all concentric.'], 'cardio')
simple('combo',
  ['{s1_de}', '{s2_de}', '{s3_de}', '{s4_de}'],
  ['{s1_en}', '{s2_en}', '{s3_en}', '{s4_en}'],
  ['Runder Rücken beim Hochnehmen der Hanteln.', 'Hüfte hängt in der Liegestützposition.'],
  ['Rounded back when lifting the dumbbells.', 'Sagging hips in the plank.'],
  ['Leichte Hanteln wählen, die Übung ist sehr anstrengend.'], ['Pick light dumbbells, this is very demanding.'], 'cardio')
simple('bear_crawl',
  ['Vierfüßlerstand, Knie schweben wenige Zentimeter über dem Boden.',
   'Rücken gerade, Hüfte auf Schulterhöhe.',
   'Gegenüberliegende Hand und Fuß gleichzeitig einen kleinen Schritt nach vorn setzen.',
   'Seiten wechseln und weiterkrabbeln.'],
  ['On all fours, knees hovering a few centimeters off the floor.',
   'Back flat, hips at shoulder height.',
   'Move the opposite hand and foot forward a small step at the same time.',
   'Switch sides and keep crawling.'],
  ['Hüfte zu hoch.', 'Knie berühren den Boden.'],
  ['Hips too high.', 'Knees touching the floor.'],
  ['Langsam ist schwerer als schnell.'], ['Slow is harder than fast.'], 'cardio')

FB = 'fullbody'
CL = lambda d, e: dict(start_de=d, start_en=e)
X(FB, 'power-clean', 'Power Clean', 'Power Clean', ['Umsetzen', 'Power Clean'], 'olympic', 'compound', 'pull', ['glutes', 'hamstrings', 'traps'], ['quads', 'upper_back', 'front_delts', 'forearms'], ['barbell'], 3, 'weight_reps', 5, [2, 5], ('olympic', {'pos': 'clean'}), 'clean', sub=CL('Hüftbreit stehen, Stange über der Fußmitte, schulterbreit greifen.', 'Stand hip-width with the bar over your midfoot, grip shoulder-width.'))
X(FB, 'hang-clean', 'Hang Clean', 'Hang Clean', ['Umsetzen aus dem Hang', 'Hang Power Clean'], 'olympic', 'compound', 'pull', ['glutes', 'hamstrings', 'traps'], ['quads', 'upper_back', 'front_delts'], ['barbell'], 3, 'weight_reps', 5, [2, 5], ('olympic', {'pos': 'hang_clean'}), 'clean', var='power-clean', sub=CL('Aufrecht mit der Stange vor den Oberschenkeln stehen und die Stange bis knapp über die Knie absenken.', 'Stand tall with the bar at your thighs and lower it to just above your knees.'))
X(FB, 'clean-and-jerk', 'Clean & Jerk', 'Clean and Jerk', ['Stoßen', 'Clean and Jerk'], 'olympic', 'compound', 'push', ['glutes', 'quads', 'front_delts', 'traps'], ['hamstrings', 'triceps', 'upper_back'], ['barbell'], 3, 'weight_reps', 5, [1, 3], ('olympic', {'pos': 'clean_jerk'}), 'clean_jerk', var='power-clean')
SN = lambda d, e: dict(start_de=d, start_en=e)
X(FB, 'snatch', 'Snatch (Reißen)', 'Snatch', ['Reißen', 'Snatch'], 'olympic', 'compound', 'pull', ['glutes', 'hamstrings', 'traps', 'side_delts'], ['quads', 'upper_back', 'triceps'], ['barbell'], 3, 'weight_reps', 5, [1, 3], ('olympic', {'pos': 'snatch'}), 'snatch', sub=SN('Hüftbreit stehen, Stange über der Fußmitte, sehr breiter Griff.', 'Stand hip-width with the bar over your midfoot, very wide grip.'))
X(FB, 'hang-snatch', 'Hang Snatch', 'Hang Snatch', ['Reißen aus dem Hang', 'Hang Power Snatch'], 'olympic', 'compound', 'pull', ['glutes', 'hamstrings', 'traps'], ['quads', 'side_delts', 'triceps'], ['barbell'], 3, 'weight_reps', 5, [2, 3], ('olympic', {'pos': 'hang_snatch'}), 'snatch', var='snatch', sub=SN('Aufrecht stehen, Stange mit breitem Griff vor den Oberschenkeln, bis über die Knie absenken.', 'Stand tall with a wide grip, bar at your thighs, and lower it to just above your knees.'))
TH = lambda d, e: dict(rack_de=d, rack_en=e)
X(FB, 'barbell-thruster', 'Thruster (Langhantel)', 'Barbell Thruster', ['Thruster', 'Squat Press'], 'olympic', 'compound', 'push', ['quads', 'glutes', 'front_delts'], ['triceps', 'abs'], ['barbell', 'rack'], 2, 'weight_reps', 4, [5, 10], ('olympic', {'pos': 'thruster'}), 'thruster', sub=TH('Langhantel vorn auf den Schultern, Ellbogen nach vorn, Füße schulterbreit.', 'Barbell on the front of your shoulders, elbows forward, feet shoulder-width.'))
X(FB, 'dumbbell-thruster', 'Thruster (Kurzhantel)', 'Dumbbell Thruster', ['KH Thruster', 'Dumbbell Thruster'], 'olympic', 'compound', 'push', ['quads', 'glutes', 'front_delts'], ['triceps', 'abs'], ['dumbbell'], 1, 'weight_reps', 4, [8, 12], ('olympic', {'pos': 'thruster', 'prop': 'dumbbell'}), 'thruster', var='barbell-thruster', sub=TH('Kurzhanteln auf den Schultern, Füße schulterbreit.', 'Dumbbells on your shoulders, feet shoulder-width.'))
X(FB, 'russian-kettlebell-swing', 'Kettlebell Swing (russisch)', 'Russian Kettlebell Swing', ['Kettlebell Swing', 'KB Swing', 'Russian Swing'], 'strength', 'compound', 'hinge', ['glutes', 'hamstrings'], ['lower_back', 'abs', 'forearms'], ['kettlebell'], 1, 'weight_reps', 4, [15, 20], ('hinge', {'style': 'swing'}), 'kb_swing', sub=KS('Kettlebell schwingt bis auf Brusthöhe, Körper oben gerade wie im Stand.', 'The kettlebell floats to chest height, body straight at the top like standing.'))
X(FB, 'american-kettlebell-swing', 'Kettlebell Swing (amerikanisch)', 'American Kettlebell Swing', ['American Swing', 'Overhead Swing'], 'strength', 'compound', 'hinge', ['glutes', 'hamstrings', 'front_delts'], ['lower_back', 'abs'], ['kettlebell'], 2, 'weight_reps', 4, [12, 15], ('hinge', {'style': 'swing', 'american': True}), 'kb_swing', var='russian-kettlebell-swing', sub=KS('Kettlebell schwingt bis über den Kopf, Boden der Kettlebell zeigt nach oben.', 'The kettlebell swings overhead with its bottom pointing up.'))
X(FB, 'kettlebell-snatch', 'Kettlebell Snatch', 'Kettlebell Snatch', ['KB Snatch', 'Kettlebell Reißen'], 'strength', 'compound', 'pull', ['glutes', 'hamstrings', 'front_delts'], ['traps', 'abs', 'forearms'], ['kettlebell'], 3, 'weight_reps', 4, [6, 10], ('olympic', {'pos': 'kb_snatch'}), 'kb_snatch', uni=True, var='russian-kettlebell-swing')
X(FB, 'kettlebell-clean-and-press', 'Kettlebell Clean & Press', 'Kettlebell Clean and Press', ['KB Clean and Press', 'Kettlebell Umsetzen und Drücken'], 'strength', 'compound', 'push', ['front_delts', 'glutes'], ['hamstrings', 'triceps', 'abs'], ['kettlebell'], 2, 'weight_reps', 4, [5, 8], ('olympic', {'pos': 'kb_clean_press'}), 'kb_clean_press', uni=True)
X(FB, 'turkish-get-up', 'Turkish Get-up', 'Turkish Get-up', ['Türkisches Aufstehen', 'TGU', 'Get Up'], 'strength', 'compound', 'static', ['abs', 'front_delts', 'glutes'], ['obliques', 'triceps', 'quads'], ['kettlebell'], 3, 'weight_reps', 3, [1, 3], ('olympic', {'pos': 'turkish'}), 'tgu', uni=True)
BU = lambda xd, xe, fd, fe: dict(extra_de=xd, extra_en=xe, finish_de=fd, finish_en=fe)
X(FB, 'burpee', 'Burpee', 'Burpee', ['Burpees', 'Strecksprung Liegestütz'], 'cardio', 'compound', 'push', ['quads', 'chest'], ['front_delts', 'triceps', 'abs', 'glutes'], ['none'], 1, 'reps', 3, [8, 15], ('jump', {'pos': 'burpee'}), 'burpee', sub=BU(' und optional einen Liegestütz machen', ' and optionally do a push-up', 'Explosiv nach oben springen und über dem Kopf klatschen.', 'Jump up explosively and clap overhead.'))
JP = lambda sd, se, ld, le, rd, re_: dict(setup_de=sd, setup_en=se, land_de=ld, land_en=le, reset_de=rd, reset_en=re_)
X(FB, 'box-jump', 'Box Jump', 'Box Jump', ['Box Jumps', 'Kastensprung'], 'plyometric', 'compound', 'squat', ['quads', 'glutes'], ['calves', 'hamstrings'], ['box'], 2, 'reps', 4, [3, 6], ('jump', {'pos': 'box_jump'}), 'jump', sub=JP('Schulterbreit etwa 30 cm vor einer stabilen Box stehen.', 'Stand shoulder-width about 30 cm in front of a sturdy box.', 'Weich und leise in der Hocke mitten auf der Box landen.', 'Land softly and quietly in a squat in the middle of the box.', 'Aufrichten und rückwärts herabsteigen, nicht springen.', 'Stand up and step down backward, do not jump down.'))
X(FB, 'broad-jump', 'Broad Jump', 'Broad Jump', ['Weitsprung aus dem Stand', 'Standing Long Jump'], 'plyometric', 'compound', 'squat', ['glutes', 'quads'], ['hamstrings', 'calves'], ['none'], 2, 'reps', 4, [3, 6], ('jump', {'pos': 'broad_jump'}), 'jump', var='box-jump', sub=JP('Schulterbreit stehen, genug Platz nach vorn.', 'Stand shoulder-width with plenty of space ahead.', 'Weit nach vorn springen und weich in der Hocke landen.', 'Jump as far forward as you can and land softly in a squat.', 'Kurz stabilisieren, zurückgehen, nächster Sprung.', 'Stabilize, walk back, next jump.'))
X(FB, 'jump-squat', 'Jump Squat', 'Jump Squat', ['Sprungkniebeuge', 'Squat Jump'], 'plyometric', 'compound', 'squat', ['quads', 'glutes'], ['calves', 'hamstrings'], ['none'], 1, 'reps', 3, [8, 12], ('jump', {'pos': 'jump_squat'}), 'jump', var='barbell-back-squat', sub=JP('Schulterbreit stehen, Hände vor der Brust oder an den Seiten.', 'Stand shoulder-width, hands at your chest or sides.', 'Weich auf den Fußballen landen und direkt in die nächste Kniebeuge abfedern.', 'Land softly on the balls of your feet and absorb straight into the next squat.', 'Ohne lange Pause in die nächste Wiederholung.', 'Go into the next rep without a long pause.'))
BT = lambda sd, se, m1d, m1e, m2d, m2e: dict(setup_de=sd, setup_en=se, move1_de=m1d, move1_en=m1e, move2_de=m2d, move2_en=m2e)
X(FB, 'medicine-ball-slam', 'Medizinball-Slam', 'Medicine Ball Slam', ['Ball Slam', 'Slam Ball', 'Medizinball werfen'], 'plyometric', 'compound', 'pull', ['abs', 'lats'], ['front_delts', 'glutes', 'triceps'], ['medicine_ball'], 1, 'reps', 3, [8, 15], ('olympic', {'pos': 'slam'}), 'ball_throw', sub=BT('Schulterbreit stehen, Slam Ball über den Kopf halten, Arme gestreckt.', 'Stand shoulder-width holding the slam ball overhead with straight arms.', 'Ball mit voller Kraft vor die Füße auf den Boden schmettern.', 'Slam the ball into the floor in front of your feet with full force.', 'Dabei in die Hüfte und leicht in die Knie gehen.', 'Hinge at the hips and bend your knees slightly as you do.'))
X(FB, 'wall-ball', 'Wall Ball', 'Wall Ball', ['Wall Balls', 'Wandball'], 'plyometric', 'compound', 'squat', ['quads', 'glutes', 'front_delts'], ['triceps', 'abs'], ['medicine_ball'], 1, 'reps', 3, [10, 20], ('olympic', {'pos': 'wall_ball'}), 'ball_throw', sub=BT('Etwa eine Armlänge vor einer Wand stehen, Medizinball vor der Brust.', 'Stand about an arm’s length from a wall with a medicine ball at your chest.', 'In die tiefe Kniebeuge gehen.', 'Squat down deep.', 'Explosiv aufstehen und den Ball an ein Ziel hoch an der Wand werfen.', 'Stand up explosively and throw the ball to a target high on the wall.'))
SL = lambda gd, ge, ld, le, dd, de_: dict(grip_de=gd, grip_en=ge, lean_de=ld, lean_en=le, dir_de=dd, dir_en=de_)
X(FB, 'sled-push', 'Schlitten schieben (Sled Push)', 'Sled Push', ['Sled Push', 'Schlitten schieben', 'Prowler'], 'cardio', 'compound', 'push', ['quads', 'glutes'], ['calves', 'front_delts', 'triceps'], ['sled'], 1, 'distance_time', 4, None, ('carry', {'pos': 'sled_push'}), 'sled', sub=SL('hoch oder tief mit gestreckten Armen fassen.', 'high or low with straight arms.', 'etwa 45° nach vorn lehnen.', 'leans forward about 45°.', 'nach vorn schieben.', 'pushing forward.'))
X(FB, 'sled-pull', 'Schlitten ziehen', 'Sled Pull', ['Sled Pull', 'Sled Drag', 'Schlitten rückwärts ziehen'], 'cardio', 'compound', 'pull', ['quads', 'upper_back'], ['glutes', 'biceps', 'forearms'], ['sled'], 1, 'distance_time', 4, None, ('carry', {'pos': 'sled_pull'}), 'sled', var='sled-push', sub=SL('am Seil oder Gurt mit beiden Händen fassen.', 'by the rope or straps with both hands.', 'leicht nach hinten lehnen, Knie gebeugt.', 'leans back slightly, knees bent.', 'rückwärts gehen.', 'walking backward.'))
CB = lambda *a: dict(s1_de=a[0], s1_en=a[1], s2_de=a[2], s2_en=a[3], s3_de=a[4], s3_en=a[5], s4_de=a[6], s4_en=a[7])
X(FB, 'man-maker', 'Man Maker', 'Man Maker', ['Man Makers'], 'cardio', 'compound', 'push', ['chest', 'front_delts', 'quads'], ['upper_back', 'triceps', 'abs'], ['dumbbell'], 3, 'reps', 3, [5, 10], ('jump', {'pos': 'man_maker'}), 'combo', var='burpee', sub=CB(
    'Mit Kurzhanteln in die Liegestützposition, Hände auf den Hanteln.', 'Get into a plank with your hands on the dumbbells.',
    'Einen Liegestütz machen, dann mit jeder Hand einmal rudern.', 'Do a push-up, then row once with each hand.',
    'Füße zu den Händen springen und die Hanteln auf die Schultern umsetzen.', 'Jump your feet to your hands and clean the dumbbells to your shoulders.',
    'Mit einer Kniebeuge aufstehen und die Hanteln über den Kopf drücken.', 'Squat up and press the dumbbells overhead.'))
X(FB, 'devil-press', 'Devil Press', 'Devil Press', ['Devils Press'], 'cardio', 'compound', 'push', ['glutes', 'hamstrings', 'front_delts'], ['chest', 'triceps', 'abs'], ['dumbbell'], 3, 'reps', 3, [6, 10], ('jump', {'pos': 'devil_press'}), 'combo', var='burpee', sub=CB(
    'Zwei Kurzhanteln am Boden halten und in die Liegestützposition springen.', 'Hold two dumbbells on the floor and jump back into a plank.',
    'Brust zum Boden, dann zurück in die Liegestützposition.', 'Lower your chest to the floor, then push back up.',
    'Füße zu den Händen springen, Rücken gerade.', 'Jump your feet to your hands with a flat back.',
    'Hanteln in einem Zug zwischen den Beinen schwingen und über den Kopf reißen.', 'Swing the dumbbells between your legs and snatch them overhead in one motion.'))
X(FB, 'bear-crawl', 'Bear Crawl', 'Bear Crawl', ['Bärengang', 'Bear Walk'], 'cardio', 'compound', 'static', ['abs', 'front_delts'], ['quads', 'triceps', 'hip_flexors'], ['none'], 1, 'distance_time', 3, None, ('carry', {'pos': 'bear_crawl'}), 'bear_crawl')

# ============================== CALISTHENICS ==============================
simple('muscle_up',
  ['{grip_de}',
   'Explosiven Klimmzug ziehen, die Brust kommt bis zur {bar_de}.',
   'Oberkörper nach vorn über die Hände kippen, Ellbogen kommen nach oben.',
   'Aus der tiefen Stützposition nach oben drücken, bis die Arme gestreckt sind.',
   'Kontrolliert zurück in den Hang.'],
  ['{grip_en}',
   'Do an explosive pull-up bringing your chest to the {bar_en}.',
   'Tip your torso forward over your hands as your elbows come up.',
   'Press up from the deep support until your arms are straight.',
   'Lower back into the hang under control.'],
  ['Zu wenig Zughöhe.', 'Ein Arm kommt vor dem anderen über die Stange.'],
  ['Not pulling high enough.', 'One arm getting over before the other.'],
  ['Voraussetzung: etwa 10 saubere Klimmzüge und 10 Dips.'], ['Prerequisite: about 10 clean pull-ups and 10 dips.'], 'pull')
simple('ring_row',
  ['Ringe auf Hüfthöhe einstellen und mit gestreckten Armen greifen.',
   'Körper gerade, Fersen am Boden, zurücklehnen.',
   'Brust zu den Ringen ziehen, am Ende die Handflächen leicht nach außen drehen.',
   'Kontrolliert ablassen.'],
  ['Set the rings at hip height and hold them with straight arms.',
   'Body straight, heels down, lean back.',
   'Pull your chest to the rings and rotate your palms slightly out at the end.',
   'Lower under control.'],
  ['Hüfte hängt durch.', 'Schultern ziehen hoch.'],
  ['Sagging hips.', 'Shrugging the shoulders.'],
  ['Je weiter die Füße vorn, desto schwerer.'], ['The further forward your feet, the harder it gets.'], 'pull')
simple('archer',
  ['{setup_de}',
   'Körper zu einer Seite verlagern, dieser Arm beugt sich.',
   'Der andere Arm bleibt fast gestreckt und hilft nur.',
   'Zurück zur Mitte und zur anderen Seite.'],
  ['{setup_en}',
   'Shift your body to one side, that arm bends.',
   'The other arm stays almost straight and only assists.',
   'Return to the middle and go to the other side.'],
  ['Hilfsarm beugt sich stark.', 'Hüfte dreht sich weg.'],
  ['Bending the assisting arm a lot.', 'Hip rotating away.'],
  ['Vorstufe für einarmige Varianten.'], ['A step toward one-arm variations.'])
simple('typewriter',
  ['An die Stange hängen, Griff deutlich breiter als schulterbreit.',
   'Hochziehen, bis das Kinn über der Stange ist.',
   'Oben seitlich zur einen Hand schieben, ohne abzusinken.',
   'Zur anderen Hand schieben.',
   'Zurück zur Mitte und kontrolliert ablassen.'],
  ['Hang from the bar with a grip well wider than shoulder width.',
   'Pull up until your chin is over the bar.',
   'Slide sideways toward one hand without dropping.',
   'Slide over to the other hand.',
   'Return to the middle and lower under control.'],
  ['Absinken beim seitlichen Schieben.', 'Schwung aus den Beinen.'],
  ['Dropping while sliding sideways.', 'Swinging the legs.'],
  ['Gute Vorbereitung für einarmige Klimmzüge.'], ['Good preparation for one-arm pull-ups.'], 'pull')
simple('planche_lean',
  ['Liegestützposition, Hände auf Höhe der Hüfte, Finger nach außen oder hinten gedreht.',
   'Schultern weit vor die Hände schieben.',
   'Brust kontrolliert zum Boden absenken, Ellbogen nah am Körper.',
   'Zurück nach oben drücken, ohne die Schulterposition zu verlieren.'],
  ['Push-up position with your hands at hip level, fingers turned out or back.',
   'Shift your shoulders well in front of your hands.',
   'Lower your chest to the floor under control, elbows close to your body.',
   'Press back up without losing the shoulder position.'],
  ['Schultern wandern zurück über die Hände.', 'Hüfte hängt durch.'],
  ['Shoulders drifting back over the hands.', 'Sagging hips.'],
  ['Handgelenke vorher gut aufwärmen.'], ['Warm up your wrists well first.'])
simple('lever',
  ['An Stange oder Ringen hängen, Arme gestreckt.',
   'Knie eng zur Brust ziehen (Tuck).',
   '{move_de}',
   'Arme gestreckt, Schultern aktiv.',
   'Position halten, dann kontrolliert zurück.'],
  ['Hang from a bar or rings with straight arms.',
   'Pull your knees tight to your chest (tuck).',
   '{move_en}',
   'Arms straight, shoulders active.',
   'Hold, then return under control.'],
  ['Arme beugen sich.', 'Hüfte sinkt ab.'],
  ['Bending the arms.', 'Hips dropping.'],
  ['{tip_de}'], ['{tip_en}'], 'hold')
simple('skin_cat',
  ['An Ringen oder Stange hängen, Arme gestreckt.',
   'Knie zur Brust ziehen und die Beine zwischen den Armen nach hinten oben führen.',
   'Weiter nach hinten rotieren, bis du kopfüber und dann rückwärts hängst.',
   'Nur so weit gehen, wie es für die Schultern angenehm ist.',
   'Langsam denselben Weg zurück.'],
  ['Hang from rings or a bar with straight arms.',
   'Pull your knees to your chest and bring your legs back and up between your arms.',
   'Keep rotating back until you hang upside down and then behind.',
   'Only go as far as is comfortable for your shoulders.',
   'Return the same way slowly.'],
  ['Zu schnell in die Endposition.', 'Arme beugen sich.'],
  ['Rushing into the end position.', 'Bending the arms.'],
  ['Gute Übung für Schulterbeweglichkeit, langsam steigern.'], ['A great shoulder mobility drill, progress slowly.'], 'hold')
simple('handstand',
  ['Hände etwa 20 cm vor der Wand schulterbreit aufsetzen.',
   'In den Handstand an die Wand schwingen.',
   'Arme gestreckt, Schultern zu den Ohren gedrückt.',
   'Bauch und Gesäß fest, Körper gerade.',
   'Position halten und kontrolliert abrollen oder abgehen.'],
  ['Place your hands shoulder-width about 20 cm from the wall.',
   'Kick up into a handstand against the wall.',
   'Arms straight, shoulders pushed toward your ears.',
   'Abs and glutes tight, body straight.',
   'Hold, then come down under control.'],
  ['Starkes Hohlkreuz.', 'Ellbogen beugen sich.'],
  ['Heavy lower-back arch.', 'Elbows bending.'],
  ['Mit dem Bauch zur Wand ist die Position gerader als mit dem Rücken zur Wand.'], ['Belly to the wall gives a straighter line than back to the wall.'], 'hold')
simple('human_flag',
  ['Eine senkrechte Stange mit beiden Händen greifen, untere Hand weit unten, obere Hand über dem Kopf.',
   'Untere Hand drückt, obere Hand zieht.',
   'Körper seitlich abheben, Knie zur Brust (Tuck).',
   'Position so waagerecht wie möglich halten.'],
  ['Grip a vertical pole with both hands, bottom hand low and top hand overhead.',
   'Push with the bottom hand, pull with the top hand.',
   'Lift your body sideways with your knees tucked.',
   'Hold the position as horizontal as possible.'],
  ['Arme gebeugt.', 'Hüfte sinkt ab.'],
  ['Bent arms.', 'Hips dropping.'],
  ['Erst Seitstütz und Klimmzüge stark machen.'], ['Build strong side planks and pull-ups first.'], 'hold')
simple('shrimp',
  ['Auf einem Bein stehen, das andere Bein nach hinten beugen und den Fuß mit der Hand halten.',
   'Freien Arm nach vorn strecken.',
   'Auf dem Standbein langsam absenken, bis das hintere Knie fast den Boden berührt.',
   'Zurück nach oben drücken.'],
  ['Stand on one leg, bend the other leg back and hold its foot with your hand.',
   'Reach your free arm forward.',
   'Lower slowly on the standing leg until the back knee almost touches the floor.',
   'Drive back up.'],
  ['Oberkörper kippt weit nach vorn.', 'Unten fallen lassen.'],
  ['Torso tipping far forward.', 'Dropping into the bottom.'],
  ['Mit einem Polster unter dem Knie üben.'], ['Practice with a pad under your knee.'])

CA = 'calisthenics'
MU = lambda gd, ge, bd, be: dict(grip_de=gd, grip_en=ge, bar_de=bd, bar_en=be)
X(CA, 'bar-muscle-up', 'Muscle-up (Stange)', 'Bar Muscle-up', ['Muscle Up', 'Bar Muscle Up'], 'calisthenics', 'compound', 'pull', ['lats', 'triceps', 'chest'], ['biceps', 'front_delts', 'abs'], ['pullup_bar'], 3, 'reps', 3, [1, 5], ('vertical_pull', {'pos': 'muscle_up'}), 'muscle_up', var='pull-up', sub=MU('An die Stange hängen, Griff schulterbreit, Daumen über der Stange.', 'Hang from the bar with a shoulder-width grip, thumbs over the bar.', 'Stange', 'bar'))
X(CA, 'ring-muscle-up', 'Muscle-up (Ringe)', 'Ring Muscle-up', ['Ring Muscle Up'], 'calisthenics', 'compound', 'pull', ['lats', 'triceps', 'chest'], ['biceps', 'front_delts', 'abs'], ['rings'], 3, 'reps', 3, [1, 5], ('vertical_pull', {'pos': 'muscle_up_rings'}), 'muscle_up', var='bar-muscle-up', sub=MU('An die Ringe hängen, falscher Griff: Handgelenke über den Ringen.', 'Hang from the rings with a false grip: wrists over the rings.', 'Höhe der Ringe', 'rings'))
X(CA, 'ring-dip', 'Ring Dips', 'Ring Dip', ['Ringdips', 'Ring Dips'], 'calisthenics', 'compound', 'push', ['chest', 'triceps'], ['front_delts', 'abs'], ['rings'], 3, 'reps', 3, [5, 10], ('horizontal_press', {'pos': 'ring_dip', 'focus': 'chest'}), 'dips', var='chest-dip', sub=dict(lean_de='Ringe eng am Körper halten und leicht nach außen drehen.', lean_en='Keep the rings close to your body and turn them slightly out.'))
X(CA, 'ring-row', 'Ring Rows', 'Ring Row', ['Ringrudern', 'Ring Rudern'], 'calisthenics', 'compound', 'pull', ['upper_back', 'lats'], ['biceps', 'rear_delts'], ['rings'], 1, 'reps', 3, [8, 15], ('horizontal_pull', {'pos': 'ring_row'}), 'ring_row', var='inverted-row')
AR = lambda d, e: dict(setup_de=d, setup_en=e)
X(CA, 'archer-push-up', 'Archer Push-up', 'Archer Push-up', ['Bogenschützen Liegestütz', 'Archer Pushup'], 'calisthenics', 'compound', 'push', ['chest', 'triceps'], ['front_delts', 'abs'], ['none'], 3, 'reps', 3, [4, 10], ('horizontal_press', {'pos': 'pushup', 'grip': 'wide'}), 'archer', uni=True, var='push-up', sub=AR('Liegestützposition mit sehr breitem Handabstand.', 'Push-up position with a very wide hand placement.'))
X(CA, 'archer-pull-up', 'Archer Pull-up', 'Archer Pull-up', ['Bogenschützen Klimmzug', 'Archer Pullup'], 'calisthenics', 'compound', 'pull', ['lats', 'biceps'], ['upper_back', 'forearms'], ['pullup_bar'], 3, 'reps', 3, [3, 6], ('pull_front', {'pos': 'archer_pullup'}), 'archer', uni=True, var='pull-up', sub=AR('An die Stange hängen, Griff sehr breit.', 'Hang from the bar with a very wide grip.'))
X(CA, 'typewriter-pull-up', 'Typewriter Pull-up', 'Typewriter Pull-up', ['Schreibmaschinen Klimmzug'], 'calisthenics', 'compound', 'pull', ['lats', 'biceps'], ['upper_back', 'forearms'], ['pullup_bar'], 3, 'reps', 3, [2, 6], ('pull_front', {'pos': 'typewriter'}), 'typewriter', var='archer-pull-up')
X(CA, 'pseudo-planche-push-up', 'Pseudo Planche Push-up', 'Pseudo Planche Push-up', ['PPPU', 'Planche Liegestütz'], 'calisthenics', 'compound', 'push', ['front_delts', 'chest', 'triceps'], ['abs', 'biceps'], ['none'], 3, 'reps', 3, [5, 10], ('horizontal_press', {'pos': 'pseudo_planche'}), 'planche_lean', var='push-up')
LV = lambda md, me, td, te: dict(move_de=md, move_en=me, tip_de=td, tip_en=te)
X(CA, 'tuck-front-lever', 'Front Lever (Tuck)', 'Tuck Front Lever', ['Front Lever', 'Tuck Front Lever'], 'calisthenics', 'compound', 'static', ['lats', 'abs'], ['rear_delts', 'upper_back', 'biceps'], ['pullup_bar'], 3, 'time', 4, None, ('plank_hold', {'pos': 'front_lever'}), 'lever', sub=LV('Arme nach unten drücken, bis der Rücken waagerecht ist und nach oben zeigt.', 'Press your arms down until your back is horizontal and facing up.', 'Arme bleiben gestreckt, das ist schwerer als es aussieht.', 'Arms stay straight, it is harder than it looks.'))
X(CA, 'tuck-back-lever', 'Back Lever (Tuck)', 'Tuck Back Lever', ['Back Lever', 'Tuck Back Lever'], 'calisthenics', 'compound', 'static', ['lats', 'chest'], ['biceps', 'abs', 'front_delts'], ['rings'], 3, 'time', 4, None, ('plank_hold', {'pos': 'back_lever'}), 'lever', var='skin-the-cat', sub=LV('Durch die Arme nach hinten drehen, bis der Rücken waagerecht ist und nach unten zeigt.', 'Rotate back through your arms until your back is horizontal and facing down.', 'Bizepssehnen vorher mit Skin the Cat vorbereiten.', 'Prepare your biceps tendons with skin the cats first.'))
X(CA, 'skin-the-cat', 'Skin the Cat', 'Skin the Cat', ['Skin the Cat', 'Katze häuten'], 'calisthenics', 'compound', 'pull', ['lats', 'abs'], ['biceps', 'chest', 'front_delts'], ['rings'], 2, 'reps', 3, [3, 6], ('vertical_pull', {'pos': 'skin_cat'}), 'skin_cat')
X(CA, 'wall-handstand-hold', 'Handstand Hold (Wand)', 'Wall Handstand Hold', ['Handstand', 'Handstand an der Wand'], 'calisthenics', 'compound', 'static', ['front_delts', 'side_delts'], ['triceps', 'traps', 'abs'], ['none'], 2, 'time', 4, None, ('plank_hold', {'pos': 'handstand'}), 'handstand')
X(CA, 'tuck-human-flag', 'Human Flag (Tuck)', 'Tuck Human Flag', ['Human Flag', 'Menschliche Fahne'], 'calisthenics', 'compound', 'static', ['obliques', 'lats'], ['front_delts', 'abs'], ['none'], 3, 'time', 4, None, ('plank_hold', {'pos': 'human_flag'}), 'human_flag')
X(CA, 'shrimp-squat', 'Shrimp Squat', 'Shrimp Squat', ['Garnelen Kniebeuge', 'Shrimp'], 'calisthenics', 'compound', 'squat', ['quads', 'glutes'], ['abs'], ['none'], 3, 'reps', 3, [3, 8], ('single_leg_squat', {'style': 'shrimp'}), 'shrimp', uni=True, var='pistol-squat')

# ============================== CARDIO ==============================
def cardio(key, de, en, mde, men, tde, ten):
    T(key, de, en, mde, men, tde, ten, 'cardio')

cardio('treadmill',
  ['Auf das Laufband stellen, Sicherheitsclip an der Kleidung befestigen.',
   '{start_de}',
   '{run_de}',
   'Aufrecht bleiben, Blick nach vorn, Arme schwingen locker.',
   'Zum Ende langsam herunterfahren.'],
  ['Step onto the treadmill and clip the safety key to your clothing.',
   '{start_en}',
   '{run_en}',
   'Stay upright, look forward, swing your arms loosely.',
   'Slow down gradually at the end.'],
  ['Am Geländer festhalten.', 'Zu nah am vorderen Rand.'],
  ['Holding the handrails.', 'Too close to the front edge.'],
  ['{tip_de}'], ['{tip_en}'])
cardio('machine_cardio',
  ['{setup_de}',
   '{move_de}',
   'Gleichmäßiges Tempo oder Intervalle nach Plan.',
   'Aufrechte Haltung, Rumpf leicht angespannt.',
   'Langsam auslaufen lassen.'],
  ['{setup_en}',
   '{move_en}',
   'Steady pace or intervals as planned.',
   'Upright posture, core lightly braced.',
   'Cool down slowly at the end.'],
  ['{m1_de}', '{m2_de}'], ['{m1_en}', '{m2_en}'],
  ['{tip_de}'], ['{tip_en}'])
cardio('rower',
  ['Füße fest in den Fußschlaufen, Griff mit gestreckten Armen.',
   'Catch: Knie gebeugt, Schienbeine senkrecht, Oberkörper leicht vorgeneigt.',
   'Zuerst mit den Beinen abdrücken, dann den Oberkörper zurücklehnen.',
   'Zuletzt den Griff zum unteren Rippenbogen ziehen.',
   'Rückweg umgekehrt: Arme, Oberkörper, dann Beine.'],
  ['Strap your feet in and hold the handle with straight arms.',
   'Catch: knees bent, shins vertical, torso leaning slightly forward.',
   'Push with your legs first, then lean your torso back.',
   'Finally pull the handle to your lower ribs.',
   'Recover in reverse: arms, torso, then legs.'],
  ['Mit den Armen zuerst ziehen.', 'Runder Rücken.'],
  ['Pulling with the arms first.', 'Rounded back.'],
  ['Etwa 60 % Beine, 20 % Rumpf, 20 % Arme.'], ['Roughly 60% legs, 20% core, 20% arms.'])
cardio('bodyweight_cardio',
  ['{setup_de}',
   '{move_de}',
   '{move2_de}',
   'Gleichmäßig weiter atmen und das Tempo halten.'],
  ['{setup_en}',
   '{move_en}',
   '{move2_en}',
   'Keep breathing evenly and hold the pace.'],
  ['Harte Landungen auf den Fersen.', 'Runder Rücken.'],
  ['Landing hard on your heels.', 'Rounded back.'],
  ['{tip_de}'], ['{tip_en}'])

CD = 'cardio'
TM = lambda sd, se, rd, re_, td, te: dict(start_de=sd, start_en=se, run_de=rd, run_en=re_, tip_de=td, tip_en=te)
X(CD, 'treadmill-walk', 'Laufband (Gehen)', 'Treadmill Walk', ['Gehen', 'Walking', 'Laufband gehen'], 'cardio', 'compound', 'static', ['quads', 'calves'], ['glutes', 'hamstrings'], ['treadmill'], 1, 'distance_time', 1, None, ('cardio_cycle', {'pos': 'walk'}), 'treadmill', sub=TM('Mit langsamem Tempo starten (3–4 km/h).', 'Start at a slow pace (3–4 km/h).', 'Auf zügiges Gehtempo steigern (5–6 km/h).', 'Increase to a brisk walking pace (5–6 km/h).', 'Ideal für die Regeneration und den Einstieg.', 'Ideal for recovery and beginners.'))
X(CD, 'treadmill-run', 'Laufband (Laufen)', 'Treadmill Run', ['Laufen', 'Running', 'Joggen'], 'cardio', 'compound', 'static', ['quads', 'calves', 'hamstrings'], ['glutes', 'hip_flexors'], ['treadmill'], 1, 'distance_time', 1, None, ('cardio_cycle', {'pos': 'run'}), 'treadmill', var='treadmill-walk', sub=TM('Einige Minuten gehen, um warm zu werden.', 'Walk for a few minutes to warm up.', 'Auf Lauftempo erhöhen, mit kurzen Schritten unter dem Körper landen.', 'Increase to running pace, landing with short steps under your body.', '1 % Steigung simuliert den Luftwiderstand im Freien.', 'A 1% incline mimics outdoor air resistance.'))
X(CD, 'incline-treadmill-walk', 'Laufband Steigung (Incline Walk)', 'Incline Treadmill Walk', ['Incline Walk', '12-3-30', 'Bergauf gehen'], 'cardio', 'compound', 'static', ['glutes', 'calves'], ['hamstrings', 'quads'], ['treadmill'], 1, 'distance_time', 1, None, ('cardio_cycle', {'pos': 'incline_walk'}), 'treadmill', var='treadmill-walk', sub=TM('Mit flachem Band und langsamem Tempo starten.', 'Start flat at a slow pace.', 'Steigung auf 8–15 % erhöhen und zügig gehen (4–6 km/h).', 'Raise the incline to 8–15% and walk briskly (4–6 km/h).', 'Nicht festhalten, sonst sinkt die Belastung stark.', 'Do not hold on, otherwise the workload drops a lot.'))
MC = lambda sd, se, md, me, m1d, m1e, m2d, m2e, td, te: dict(setup_de=sd, setup_en=se, move_de=md, move_en=me, m1_de=m1d, m1_en=m1e, m2_de=m2d, m2_en=m2e, tip_de=td, tip_en=te)
X(CD, 'stationary-bike', 'Fahrrad-Ergometer', 'Stationary Bike', ['Ergometer', 'Fahrrad', 'Spinning', 'Bike'], 'cardio', 'compound', 'static', ['quads'], ['glutes', 'hamstrings', 'calves'], ['bike'], 1, 'distance_time', 1, None, ('cardio_cycle', {'pos': 'bike'}), 'machine_cardio', sub=MC('Sattel so einstellen, dass das Bein unten fast gestreckt ist.', 'Set the saddle so your leg is almost straight at the bottom.', 'Gleichmäßig in die Pedale treten, 70–90 Umdrehungen pro Minute.', 'Pedal smoothly at 70–90 revolutions per minute.', 'Sattel zu tief.', 'Saddle too low.', 'Hüfte wackelt im Sattel.', 'Hips rocking in the saddle.', 'Gelenkschonend und gut für lange, lockere Einheiten.', 'Easy on the joints and good for long, easy sessions.'))
X(CD, 'rowing-machine', 'Rudergerät', 'Rowing Machine', ['Rudern', 'Rower', 'Concept2'], 'cardio', 'compound', 'pull', ['upper_back', 'quads', 'glutes'], ['lats', 'biceps', 'hamstrings', 'abs'], ['rower'], 2, 'distance_time', 1, None, ('cardio_cycle', {'pos': 'rower'}), 'rower')
X(CD, 'elliptical', 'Crosstrainer', 'Elliptical', ['Crosstrainer', 'Ellipsentrainer', 'Cross Trainer'], 'cardio', 'compound', 'static', ['quads', 'glutes'], ['hamstrings', 'calves', 'chest', 'upper_back'], ['machine'], 1, 'distance_time', 1, None, ('cardio_cycle', {'pos': 'elliptical'}), 'machine_cardio', sub=MC('Auf die Pedale steigen und die beweglichen Griffe fassen.', 'Step onto the pedals and hold the moving handles.', 'Flüssig treten und mit den Armen aktiv mitschieben und ziehen.', 'Stride smoothly and actively push and pull with your arms.', 'Nur auf den Zehen stehen.', 'Standing only on your toes.', 'Nach vorn auf die Griffe lehnen.', 'Leaning forward onto the handles.', 'Sehr gelenkschonend.', 'Very easy on the joints.'))
X(CD, 'stair-climber', 'Stairmaster', 'Stair Climber', ['Stairmaster', 'Stepper', 'Treppensteiger'], 'cardio', 'compound', 'static', ['glutes', 'quads'], ['calves', 'hamstrings'], ['machine'], 2, 'time', 1, None, ('cardio_cycle', {'pos': 'stairs'}), 'machine_cardio', sub=MC('Auf die Stufen steigen, Hände nur leicht am Geländer.', 'Step onto the stairs with your hands only resting lightly on the rails.', 'Ganze Fußsohle aufsetzen und Stufe für Stufe hochsteigen.', 'Place your whole foot and climb step by step.', 'Mit dem Oberkörper auf dem Geländer abstützen.', 'Leaning your body weight on the rails.', 'Nur auf den Zehenspitzen steigen.', 'Climbing only on your tiptoes.', 'Trainiert Gesäß und Beine intensiv.', 'Works your glutes and legs hard.'))
BC = lambda sd, se, md, me, m2d, m2e, td, te: dict(setup_de=sd, setup_en=se, move_de=md, move_en=me, move2_de=m2d, move2_en=m2e, tip_de=td, tip_en=te)
X(CD, 'jump-rope', 'Seilspringen', 'Jump Rope', ['Seilspringen', 'Rope Skipping', 'Springseil'], 'cardio', 'compound', 'static', ['calves'], ['quads', 'forearms', 'front_delts'], ['jump_rope'], 1, 'time', 3, None, ('cardio_cycle', {'pos': 'jump_rope'}), 'bodyweight_cardio', sub=BC('Seil auf die richtige Länge einstellen: Griffe reichen bis unter die Achseln.', 'Adjust the rope: handles reach your armpits.', 'Seil aus den Handgelenken drehen, Ellbogen am Körper.', 'Turn the rope with your wrists, elbows close to your body.', 'Mit kleinen Sprüngen auf den Fußballen über das Seil springen.', 'Hop over it with small jumps on the balls of your feet.', 'Wenige Zentimeter Sprunghöhe reichen.', 'A few centimeters of height is enough.'))
X(CD, 'jumping-jacks', 'Jumping Jacks', 'Jumping Jacks', ['Hampelmann', 'Jumping Jack'], 'cardio', 'compound', 'static', ['calves', 'side_delts'], ['quads', 'glutes', 'abductors'], ['none'], 1, 'time', 3, None, ('jump', {'pos': 'jacks'}), 'bodyweight_cardio', sub=BC('Aufrecht stehen, Füße zusammen, Arme an den Seiten.', 'Stand tall, feet together, arms at your sides.', 'Mit einem Sprung die Beine grätschen und die Arme seitlich über den Kopf führen.', 'Jump your feet apart and bring your arms out and overhead.', 'Zurückspringen in die Ausgangsposition.', 'Jump back to the start.', 'Gut zum Aufwärmen.', 'Great as a warm-up.'))
X(CD, 'high-knees', 'High Knees', 'High Knees', ['Kniehebelauf', 'Skippings'], 'cardio', 'compound', 'static', ['hip_flexors', 'quads'], ['calves', 'abs'], ['none'], 1, 'time', 3, None, ('cardio_cycle', {'pos': 'high_knees'}), 'bodyweight_cardio', sub=BC('Aufrecht stehen, Arme angewinkelt.', 'Stand tall with your arms bent.', 'Auf der Stelle laufen und die Knie bis auf Hüfthöhe ziehen.', 'Run in place and drive your knees up to hip height.', 'Arme schwingen im Gegentakt mit.', 'Swing your arms in opposition.', 'Leise auf den Fußballen landen.', 'Land quietly on the balls of your feet.'))
X(CD, 'butt-kicks', 'Butt Kicks', 'Butt Kicks', ['Anfersen', 'Anfersen Lauf'], 'cardio', 'compound', 'static', ['hamstrings'], ['calves', 'quads'], ['none'], 1, 'time', 3, None, ('cardio_cycle', {'pos': 'butt_kicks'}), 'bodyweight_cardio', sub=BC('Aufrecht stehen, Arme angewinkelt.', 'Stand tall with your arms bent.', 'Auf der Stelle laufen und die Fersen Richtung Gesäß ziehen.', 'Run in place and kick your heels toward your glutes.', 'Oberkörper bleibt aufrecht.', 'Keep your torso upright.', 'Gut zum Aufwärmen vor dem Laufen.', 'A good warm-up before running.'))
X(CD, 'assault-bike', 'Assault Bike', 'Assault Bike', ['Air Bike', 'Assault Bike', 'Echo Bike'], 'cardio', 'compound', 'static', ['quads', 'front_delts'], ['glutes', 'chest', 'upper_back', 'triceps'], ['bike'], 2, 'time', 1, None, ('cardio_cycle', {'pos': 'assault'}), 'machine_cardio', sub=MC('Sattel einstellen, Hände an die beweglichen Griffe.', 'Adjust the saddle and grab the moving handles.', 'Gleichzeitig treten und mit den Armen drücken und ziehen.', 'Pedal while pushing and pulling with your arms.', 'Nur mit den Beinen arbeiten.', 'Working with the legs only.', 'Zu schnell starten und einbrechen.', 'Starting too fast and fading.', 'Der Luftwiderstand steigt mit dem Tempo, ideal für Intervalle.', 'Air resistance rises with speed, ideal for intervals.'))
X(CD, 'skierg', 'SkiErg', 'SkiErg', ['Ski Ergometer', 'Skierg'], 'cardio', 'compound', 'pull', ['lats', 'triceps', 'abs'], ['glutes', 'hamstrings', 'front_delts'], ['machine'], 2, 'distance_time', 1, None, ('cardio_cycle', {'pos': 'skierg'}), 'machine_cardio', sub=MC('Vor das Gerät stellen und beide Griffe über dem Kopf fassen.', 'Stand in front of the machine and grab both handles overhead.', 'Griffe kraftvoll nach unten ziehen, dabei in Hüfte und Knie beugen.', 'Pull the handles down powerfully while hinging at the hips and bending the knees.', 'Nur aus den Armen ziehen.', 'Pulling with the arms only.', 'Runder Rücken unten.', 'Rounded back at the bottom.', 'Die Kraft kommt aus dem Rumpf, nicht nur aus den Armen.', 'The power comes from your core, not just your arms.'))
X(CD, 'shadow-boxing', 'Schattenboxen', 'Shadow Boxing', ['Shadow Boxing', 'Schattenboxen'], 'cardio', 'compound', 'rotation', ['front_delts', 'obliques'], ['triceps', 'calves', 'abs'], ['none'], 1, 'time', 3, None, ('cardio_cycle', {'pos': 'shadow_boxing'}), 'bodyweight_cardio', sub=BC('Boxstellung: Schrittstellung, Fäuste vor dem Kinn, Knie leicht gebeugt.', 'Boxing stance: staggered feet, fists at your chin, knees soft.', 'Schnelle Schläge in die Luft, nach jedem Schlag die Faust zurück zum Kinn.', 'Throw quick punches in the air and bring each fist back to your chin.', 'Leichtfüßig auf den Ballen bleiben und die Hüfte mitdrehen.', 'Stay light on the balls of your feet and rotate your hips.', 'Arme nie ganz durchstrecken.', 'Never fully lock out your arms.'))

# ============================== MOBILITY / DEHNEN ==============================
def mob(key, de, en, mde, men, tde, ten, br='stretch'):
    T(key, de, en, mde, men, tde, ten, br)

mob('stretch',
  ['{s1_de}', '{s2_de}', '{s3_de}', '{s4_de}'],
  ['{s1_en}', '{s2_en}', '{s3_en}', '{s4_en}'],
  ['Wippen oder ruckartig dehnen.', 'In stechenden Schmerz hinein dehnen.'],
  ['Bouncing or jerking into the stretch.', 'Stretching into sharp pain.'],
  ['{tip_de}'], ['{tip_en}'])
mob('flow',
  ['{s1_de}', '{s2_de}', '{s3_de}', '{s4_de}'],
  ['{s1_en}', '{s2_en}', '{s3_en}', '{s4_en}'],
  ['Zu schnell durch die Positionen.', 'Luft anhalten.'],
  ['Rushing through the positions.', 'Holding your breath.'],
  ['{tip_de}'], ['{tip_en}'])
mob('foam',
  ['{s1_de}', '{s2_de}',
   'Langsam vor und zurück rollen, etwa 2–3 cm pro Sekunde.',
   'Auf empfindlichen Punkten kurz verweilen und ruhig atmen.'],
  ['{s1_en}', '{s2_en}',
   'Roll slowly back and forth, about 2–3 cm per second.',
   'Pause briefly on tender spots and breathe calmly.'],
  ['Zu schnell rollen.', 'Direkt über Gelenke oder den unteren Rücken rollen.'],
  ['Rolling too fast.', 'Rolling directly over joints or the lower back.'],
  ['30–60 Sekunden pro Bereich reichen.'], ['30–60 seconds per area is enough.'])

MO = 'mobility'
ST = lambda *a: dict(s1_de=a[0], s1_en=a[1], s2_de=a[2], s2_en=a[3], s3_de=a[4], s3_en=a[5], s4_de=a[6], s4_en=a[7], tip_de=a[8], tip_en=a[9])
X(MO, 'couch-stretch', 'Hüftbeuger-Dehnung (Couch Stretch)', 'Couch Stretch', ['Couch Stretch', 'Hüftbeuger Dehnung'], 'stretching', 'isolation', 'static', ['hip_flexors', 'quads'], ['abs'], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'couch'}), 'stretch', uni=True, sub=ST(
    'Mit dem Rücken zu einer Wand oder Couch knien.', 'Kneel with your back to a wall or couch.',
    'Ein Knie nah an die Wand, den Fußrücken an die Wand legen.', 'Put one knee close to the wall with the top of the foot against it.',
    'Den anderen Fuß vorn aufstellen, Oberkörper aufrichten.', 'Place the other foot in front and lift your torso upright.',
    'Gesäß anspannen und das Becken leicht nach vorn schieben.', 'Squeeze your glutes and tuck your pelvis slightly forward.',
    'Ideal nach langem Sitzen.', 'Ideal after long periods of sitting.'))
X(MO, '90-90-hip-switch', '90/90 Hip Switch', '90/90 Hip Switch', ['90 90', 'Hip Switch', '90/90'], 'mobility', 'isolation', 'rotation', ['glutes', 'hip_flexors'], ['adductors', 'abductors'], ['none'], 1, 'reps', 2, [8, 12], ('stretch_hold', {'pos': '90_90'}), 'flow', sub=ST(
    'Auf den Boden setzen, beide Knie 90° gebeugt.', 'Sit on the floor with both knees bent 90°.',
    'Ein Bein liegt vor dir, das andere seitlich hinter dir.', 'One leg lies in front of you, the other to the side behind you.',
    'Beide Knie gleichzeitig zur anderen Seite drehen.', 'Rotate both knees over to the other side at the same time.',
    'Oberkörper bleibt aufrecht, Hände bei Bedarf hinten abstützen.', 'Keep your torso upright, support yourself with your hands behind if needed.',
    'Langsam wechseln, die Hüfte wird mit jeder Wiederholung lockerer.', 'Switch slowly, your hips loosen with each rep.'))
X(MO, 'worlds-greatest-stretch', "World's Greatest Stretch", "World's Greatest Stretch", ['Worlds Greatest Stretch', 'Spiderman mit Rotation'], 'mobility', 'compound', 'rotation', ['hip_flexors', 'upper_back'], ['hamstrings', 'glutes', 'adductors'], ['none'], 1, 'reps', 2, [5, 8], ('stretch_hold', {'pos': 'worlds_greatest'}), 'flow', uni=True, sub=ST(
    'Aus dem Stand einen großen Ausfallschritt nach vorn machen.', 'Take a big lunge forward from standing.',
    'Hand auf der Seite des vorderen Beins innen neben den Fuß setzen.', 'Place the hand on the front-leg side inside your foot.',
    'Ellbogen Richtung Fußknöchel senken, dann den Arm zur Decke drehen.', 'Drop your elbow toward your ankle, then rotate that arm to the ceiling.',
    'Hand zurück zum Boden und Seite wechseln.', 'Bring the hand back down and switch sides.',
    'Perfekt als Aufwärmübung vor jedem Training.', 'A perfect warm-up before any workout.'))
X(MO, 'cat-cow', 'Cat-Cow', 'Cat-Cow', ['Katze-Kuh', 'Cat Camel', 'Katzenbuckel'], 'mobility', 'isolation', 'static', ['lower_back', 'upper_back'], ['abs', 'neck'], ['none'], 1, 'reps', 2, [8, 12], ('stretch_hold', {'pos': 'cat_cow'}), 'flow', sub=ST(
    'Vierfüßlerstand: Hände unter den Schultern, Knie unter der Hüfte.', 'Get on all fours: hands under shoulders, knees under hips.',
    'Beim Ausatmen den Rücken rund machen und das Kinn zur Brust ziehen.', 'Exhaling, round your back and tuck your chin.',
    'Beim Einatmen den Rücken senken, Brust nach vorn, Blick nach vorn.', 'Inhaling, drop your back, chest forward, look ahead.',
    'Langsam im Atemrhythmus wechseln.', 'Switch slowly with your breath.',
    'Jeden Wirbel einzeln bewegen.', 'Move each vertebra individually.'))
X(MO, 'open-book', 'Thoracic Rotation (offenes Buch)', 'Open Book Thoracic Rotation', ['Open Book', 'Offenes Buch', 'Brustwirbelsäulen Rotation'], 'mobility', 'isolation', 'rotation', ['upper_back'], ['chest', 'obliques'], ['none'], 1, 'reps', 2, [8, 10], ('stretch_hold', {'pos': 'open_book'}), 'flow', uni=True, sub=ST(
    'Auf die Seite legen, Hüfte und Knie 90° gebeugt, Arme gestreckt vor der Brust.', 'Lie on your side with hips and knees bent 90°, arms straight in front of your chest.',
    'Knie bleiben übereinander am Boden.', 'Keep your knees stacked on the floor.',
    'Oberen Arm in einem Bogen über die Decke zur anderen Seite öffnen und mit dem Blick folgen.', 'Open the top arm in an arc over to the other side and follow it with your eyes.',
    'Kurz halten und zurück.', 'Hold briefly and return.',
    'Ein Kissen unter dem Kopf macht es angenehmer.', 'A pillow under your head makes it more comfortable.'))
X(MO, 'doorway-chest-stretch', 'Brustdehnung am Türrahmen', 'Doorway Chest Stretch', ['Türrahmen Dehnung', 'Brustdehnung'], 'stretching', 'isolation', 'static', ['chest'], ['front_delts'], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'doorway_chest'}), 'stretch', uni=True, sub=ST(
    'In einen Türrahmen stellen.', 'Stand in a doorway.',
    'Unterarm mit 90° gebeugtem Ellbogen an den Rahmen legen, Ellbogen auf Schulterhöhe.', 'Place your forearm on the frame with the elbow bent 90° at shoulder height.',
    'Mit einem Schritt nach vorn gehen, bis du die Dehnung in der Brust spürst.', 'Step forward until you feel the stretch in your chest.',
    'Halten, dann Seite wechseln.', 'Hold, then switch sides.',
    'Höhere Ellbogenposition dehnt mehr den unteren Brustanteil.', 'A higher elbow stretches more of the lower chest.'))
X(MO, 'lat-stretch', 'Lat-Dehnung', 'Lat Stretch', ['Lat Dehnung', 'Latissimus Dehnung'], 'stretching', 'isolation', 'static', ['lats'], ['triceps'], ['rack'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'lat'}), 'stretch', sub=ST(
    'Mit beiden Händen eine Stange oder einen Rahmen auf Hüfthöhe fassen.', 'Grab a bar or rack at hip height with both hands.',
    'Zurückgehen und die Hüfte nach hinten schieben, Arme gestreckt.', 'Step back and push your hips back with straight arms.',
    'Oberkörper sinkt zwischen die Arme.', 'Let your chest sink between your arms.',
    'Gewicht etwas zur Seite verlagern, um eine Seite stärker zu dehnen.', 'Shift your weight to one side to stretch it more.',
    'Gut vor Überkopfübungen und Klimmzügen.', 'Good before overhead lifts and pull-ups.'))
X(MO, 'hamstring-stretch', 'Hamstring-Dehnung', 'Hamstring Stretch', ['Beinbeuger Dehnung', 'Hamstring Dehnung'], 'stretching', 'isolation', 'static', ['hamstrings'], ['calves', 'lower_back'], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'hamstring'}), 'stretch', sub=ST(
    'Aufrecht stehen, Beine gestreckt, Knie nicht durchgedrückt.', 'Stand tall with straight legs, knees not locked.',
    'Hüfte nach hinten schieben und mit geradem Rücken nach vorn beugen.', 'Push your hips back and bend forward with a flat back.',
    'Hände Richtung Boden sinken lassen.', 'Let your hands sink toward the floor.',
    'Halten und bei jedem Ausatmen etwas tiefer gehen.', 'Hold and go a little deeper with each exhale.',
    'Gerader Rücken ist wichtiger als die Tiefe.', 'A flat back matters more than depth.'))
X(MO, 'standing-quad-stretch', 'Quadrizeps-Dehnung stehend', 'Standing Quad Stretch', ['Oberschenkel Dehnung', 'Quad Stretch'], 'stretching', 'isolation', 'static', ['quads'], ['hip_flexors'], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'quad'}), 'stretch', uni=True, sub=ST(
    'Auf einem Bein stehen, bei Bedarf an der Wand festhalten.', 'Stand on one leg, hold a wall if needed.',
    'Anderen Fuß hinter dir mit der Hand fassen.', 'Grab your other foot behind you with your hand.',
    'Ferse zum Gesäß ziehen, Knie zeigen nach unten und bleiben nebeneinander.', 'Pull your heel toward your glutes, knees pointing down and side by side.',
    'Becken leicht nach vorn schieben, halten und Seite wechseln.', 'Tuck your pelvis slightly forward, hold and switch sides.',
    'Gesäß anspannen verstärkt die Dehnung.', 'Squeezing your glutes deepens the stretch.'))
X(MO, 'wall-calf-stretch', 'Wadendehnung an der Wand', 'Wall Calf Stretch', ['Wadendehnung', 'Calf Stretch'], 'stretching', 'isolation', 'static', ['calves'], [], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'calf_wall'}), 'stretch', uni=True, sub=ST(
    'Mit den Händen an eine Wand stützen.', 'Brace your hands against a wall.',
    'Ein Bein weit nach hinten stellen, Ferse am Boden, Bein gestreckt.', 'Step one leg far back with the heel down and the leg straight.',
    'Vorderes Knie beugen und die Hüfte Richtung Wand schieben.', 'Bend your front knee and push your hips toward the wall.',
    'Halten und Seite wechseln.', 'Hold and switch sides.',
    'Mit gebeugtem hinteren Knie dehnst du den tiefen Wadenmuskel.', 'With the back knee bent you stretch the deeper calf muscle.'))
X(MO, 'pigeon-pose', 'Pigeon Pose', 'Pigeon Pose', ['Taube', 'Pigeon Stretch', 'Tauben Pose'], 'stretching', 'isolation', 'static', ['glutes'], ['hip_flexors', 'abductors'], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'pigeon'}), 'stretch', uni=True, sub=ST(
    'Aus dem Vierfüßlerstand ein Knie nach vorn hinter die Hand bringen.', 'From all fours, bring one knee forward behind your hand.',
    'Unterschenkel schräg vor dem Körper ablegen.', 'Lay your shin across in front of your body.',
    'Anderes Bein gestreckt nach hinten schieben, Hüfte gerade.', 'Slide the other leg straight back, hips square.',
    'Oberkörper aufrichten oder nach vorn ablegen, halten.', 'Stay upright or fold forward and hold.',
    'Ein Kissen unter der Hüfte hilft bei steifer Hüfte.', 'A cushion under your hip helps if you are stiff.'))
X(MO, 'childs-pose', "Child's Pose", "Child's Pose", ['Kindhaltung', 'Childs Pose', 'Balasana'], 'stretching', 'isolation', 'static', ['lower_back', 'lats'], ['glutes'], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'childs'}), 'stretch', sub=ST(
    'Auf die Knie setzen, große Zehen berühren sich.', 'Kneel down with your big toes touching.',
    'Gesäß Richtung Fersen sinken lassen.', 'Sit your hips back toward your heels.',
    'Oberkörper nach vorn ablegen, Arme lang nach vorn.', 'Fold your torso forward with your arms reaching long.',
    'Stirn auf den Boden, entspannt atmen.', 'Rest your forehead on the floor and breathe easily.',
    'Knie weiter auseinander macht es angenehmer für die Hüfte.', 'Wider knees are more comfortable for the hips.'))
X(MO, 'deep-squat-hold', 'Deep Squat Hold', 'Deep Squat Hold', ['Tiefe Hocke', 'Asian Squat', 'Squat Hold'], 'mobility', 'compound', 'squat', ['adductors', 'glutes'], ['calves', 'lower_back'], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'deep_squat'}), 'stretch', sub=ST(
    'Etwas breiter als schulterbreit stehen, Zehen leicht nach außen.', 'Stand slightly wider than shoulder-width, toes turned out.',
    'So tief wie möglich in die Hocke sinken, Fersen am Boden.', 'Sink as deep as possible into a squat, heels down.',
    'Ellbogen innen an die Knie und die Knie sanft nach außen drücken.', 'Place your elbows inside your knees and gently push them out.',
    'Brust aufrichten und halten.', 'Lift your chest and hold.',
    'Bei Bedarf an einer Stange festhalten oder Fersen erhöhen.', 'Hold onto a post or raise your heels if needed.'))
X(MO, 'band-pull-apart', 'Band Pull-Apart', 'Band Pull-Apart', ['Band Pull Apart', 'Band auseinanderziehen'], 'mobility', 'isolation', 'pull', ['rear_delts', 'upper_back'], ['traps'], ['resistance_band'], 1, 'reps', 3, [15, 25], ('fly', {'pos': 'pull_apart'}), 'flow', sub=ST(
    'Ein leichtes Band schulterbreit vor dem Körper auf Schulterhöhe halten.', 'Hold a light band shoulder-width in front of you at shoulder height.',
    'Arme fast gestreckt.', 'Arms almost straight.',
    'Band auseinanderziehen, bis es die Brust berührt.', 'Pull the band apart until it touches your chest.',
    'Kontrolliert zurück.', 'Return under control.',
    'Ideal zwischen Drücksätzen oder am Schreibtisch.', 'Ideal between pressing sets or at your desk.'))
X(MO, 'shoulder-dislocates', 'Shoulder Dislocates (Band/Stab)', 'Shoulder Dislocates', ['Schulterkreisen mit Stab', 'Dislocates', 'Pass Throughs'], 'mobility', 'isolation', 'rotation', ['front_delts', 'chest'], ['rear_delts', 'upper_back'], ['resistance_band'], 1, 'reps', 2, [10, 15], ('stretch_hold', {'pos': 'dislocates'}), 'flow', sub=ST(
    'Band oder Stab mit sehr breitem Griff vor den Oberschenkeln halten.', 'Hold a band or stick with a very wide grip in front of your thighs.',
    'Arme gestreckt in einem Bogen über den Kopf führen.', 'Bring your straight arms in an arc overhead.',
    'Weiter hinter den Körper bis zum Gesäß.', 'Continue behind your body down to your glutes.',
    'Denselben Weg zurück.', 'Return the same way.',
    'Griff schrittweise enger machen, nie mit gebeugten Armen erzwingen.', 'Narrow your grip gradually, never force it with bent arms.'))
FO = lambda d1, e1, d2, e2: dict(s1_de=d1, s1_en=e1, s2_de=d2, s2_en=e2)
X(MO, 'foam-roll-thighs', 'Faszienrolle Oberschenkel', 'Foam Roll Thighs', ['Foam Roller Oberschenkel', 'Faszienrolle Beine'], 'mobility', 'isolation', 'static', ['quads'], ['adductors', 'abductors'], ['foam_roller'], 1, 'time', 1, None, ('stretch_hold', {'pos': 'foam_thigh'}), 'foam', sub=FO(
    'Bäuchlings mit den Oberschenkeln auf die Rolle legen, Unterarme am Boden.', 'Lie face down with your thighs on the roller, forearms on the floor.',
    'Körper gerade halten, Gewicht über die Arme steuern.', 'Keep your body straight and control the pressure with your arms.'))
X(MO, 'foam-roll-upper-back', 'Faszienrolle oberer Rücken', 'Foam Roll Upper Back', ['Foam Roller Rücken', 'Faszienrolle BWS'], 'mobility', 'isolation', 'static', ['upper_back'], ['lats', 'traps'], ['foam_roller'], 1, 'time', 1, None, ('stretch_hold', {'pos': 'foam_back'}), 'foam', sub=FO(
    'Rolle quer unter den oberen Rücken legen, Füße aufgestellt.', 'Place the roller across your upper back with your feet planted.',
    'Hände hinter dem Kopf, Hüfte leicht anheben.', 'Hands behind your head, lift your hips slightly.'))
X(MO, 'knee-to-wall-ankle-mobility', 'Ankle Mobility (Knie zur Wand)', 'Knee-to-Wall Ankle Mobility', ['Knee to Wall', 'Sprunggelenk Mobilität', 'Ankle Mobility'], 'mobility', 'isolation', 'static', ['calves'], [], ['none'], 1, 'reps', 2, [10, 15], ('stretch_hold', {'pos': 'knee_to_wall'}), 'flow', uni=True, sub=ST(
    'Vor eine Wand knien, ein Fuß etwa eine Handbreit vor der Wand.', 'Kneel facing a wall with one foot about a hand-width from it.',
    'Ferse bleibt am Boden.', 'Keep your heel on the floor.',
    'Knie nach vorn über die Zehen Richtung Wand schieben.', 'Push your knee forward over your toes toward the wall.',
    'Zurück und wiederholen, Fuß schrittweise weiter wegstellen.', 'Return and repeat, moving your foot further away step by step.',
    'Hilft bei der Tiefe in der Kniebeuge.', 'Helps your squat depth.'))
X(MO, 'scorpion-stretch', 'Scorpion Stretch', 'Scorpion Stretch', ['Skorpion Dehnung', 'Scorpion'], 'mobility', 'isolation', 'rotation', ['hip_flexors', 'lower_back'], ['obliques', 'chest'], ['none'], 1, 'reps', 2, [6, 10], ('stretch_hold', {'pos': 'scorpion'}), 'flow', sub=ST(
    'Bäuchlings auf den Boden legen, Arme seitlich ausgestreckt.', 'Lie face down with your arms stretched out to the sides.',
    'Ein Bein beugen und über den Körper zur gegenüberliegenden Hand führen.', 'Bend one leg and bring it across your body toward the opposite hand.',
    'Schultern bleiben möglichst am Boden.', 'Keep your shoulders on the floor as much as possible.',
    'Zurück und Seite wechseln.', 'Return and switch sides.',
    'Langsam und kontrolliert, nicht schwingen.', 'Slow and controlled, do not swing.'))
X(MO, 'downward-dog', 'Downward Dog', 'Downward Dog', ['Herabschauender Hund', 'Down Dog'], 'stretching', 'compound', 'static', ['hamstrings', 'calves'], ['lats', 'front_delts'], ['none'], 1, 'time', 2, None, ('stretch_hold', {'pos': 'down_dog'}), 'stretch', sub=ST(
    'Aus dem Vierfüßlerstand die Hüfte nach oben hinten schieben.', 'From all fours, push your hips up and back.',
    'Arme gestreckt, Kopf zwischen den Armen.', 'Arms straight, head between your arms.',
    'Fersen Richtung Boden sinken lassen.', 'Let your heels sink toward the floor.',
    'Rücken lang, Knie bei Bedarf leicht beugen.', 'Back long, bend your knees slightly if needed.',
    'Abwechselnd die Fersen senken lockert die Waden.', 'Pedaling your heels loosens the calves.'))
