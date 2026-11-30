from ex_core import X, T

# ============================== BRUST ==============================
T('bench_press',
  ['Lege dich auf die Bank, Augen unter der Stange, Füße fest am Boden.',
   'Schulterblätter zusammen und nach unten ziehen, leichtes Hohlkreuz.',
   '{grip_de}',
   'Gewicht kontrolliert zur unteren Brust absenken, Ellbogen etwa 45° vom Körper.',
   'Kurz auf der Brust ankommen, nicht abfedern lassen.',
   'Gewicht kraftvoll nach oben drücken, bis die Arme gestreckt sind.'],
  ['Lie on the bench with your eyes under the bar and feet planted.',
   'Pull your shoulder blades back and down, keep a slight arch.',
   '{grip_en}',
   'Lower the weight under control to your lower chest, elbows about 45° from your torso.',
   'Touch the chest briefly without bouncing.',
   'Press the weight up powerfully until your arms are straight.'],
  ['Ellbogen 90° seitlich abgespreizt.', 'Gesäß hebt von der Bank ab.', 'Gewicht prallt von der Brust ab.'],
  ['Elbows flared out to 90°.', 'Hips lift off the bench.', 'Bouncing the weight off the chest.'],
  ['Drücke die Füße in den Boden, als wolltest du dich nach hinten schieben.', 'Bei schweren Sätzen einen Spotter nutzen.'],
  ['Drive your feet into the floor as if pushing yourself back.', 'Use a spotter for heavy sets.'], 'brace')
T('incline_press',
  ['Bank auf 30–45° einstellen und Füße fest aufsetzen.',
   'Schulterblätter zurück und nach unten ziehen, Brust raus.',
   '{grip_de}',
   'Gewicht zur oberen Brust knapp unter dem Schlüsselbein absenken.',
   'Senkrecht nach oben drücken, bis die Arme gestreckt sind.'],
  ['Set the bench to 30–45° and plant your feet.',
   'Pull your shoulder blades back and down, chest up.',
   '{grip_en}',
   'Lower the weight to your upper chest just below the collarbone.',
   'Press straight up until your arms are extended.'],
  ['Bank zu steil, dann arbeiten fast nur die Schultern.', 'Schultern rollen nach vorn.', 'Gewicht wird zum Hals abgesenkt.'],
  ['Bench too steep, so the shoulders take over.', 'Shoulders roll forward.', 'Lowering the weight toward the neck.'],
  ['30° reicht meist für den oberen Brustanteil.'], ['30° is usually enough to target the upper chest.'], 'brace')
T('decline_press',
  ['Beine in der Negativbank fixieren und langsam zurücklegen.',
   'Schulterblätter zusammenziehen, Rumpf fest.',
   '{grip_de}',
   'Gewicht kontrolliert zur unteren Brust absenken.',
   'Nach oben drücken, bis die Arme gestreckt sind.'],
  ['Secure your legs in the decline bench and lie back slowly.',
   'Squeeze your shoulder blades together, brace your core.',
   '{grip_en}',
   'Lower the weight under control to your lower chest.',
   'Press up until your arms are straight.'],
  ['Zu großer Bewegungsweg mit abspreizenden Ellbogen.', 'Schnelles Aufrichten nach dem Satz, dabei wird dir schwindelig.'],
  ['Too long a range with flared elbows.', 'Sitting up quickly after the set, which can make you dizzy.'],
  ['Nach dem Satz erst kurz liegen bleiben, dann aufsetzen.'], ['Stay lying for a moment after the set before sitting up.'], 'brace')
T('db_fly',
  ['Mit Kurzhanteln auf die Bank legen, Arme über der Brust, Handflächen zueinander.',
   'Ellbogen leicht gebeugt fixieren.',
   'Arme in einem weiten Bogen seitlich absenken, bis du eine Dehnung in der Brust spürst.',
   'Die Hanteln im gleichen Bogen wieder über der Brust zusammenführen.'],
  ['Lie on the bench with dumbbells over your chest, palms facing each other.',
   'Lock a slight bend in your elbows.',
   'Lower your arms in a wide arc until you feel a stretch in your chest.',
   'Bring the dumbbells back together over your chest in the same arc.'],
  ['Ellbogen werden gebeugt, aus dem Fliegenden wird Drücken.', 'Zu tief absenken, das belastet die Schultern.'],
  ['Bending the elbows so it turns into a press.', 'Lowering too far, which strains the shoulders.'],
  ['Stell dir vor, du umarmst einen großen Baum.'], ['Imagine hugging a large tree.'])
T('cable_fly',
  ['Griffe an den Kabeln {height_de} einstellen und je einen Griff nehmen.',
   'Einen Schritt nach vorn, leichte Schrittstellung, Oberkörper leicht nach vorn.',
   'Ellbogen leicht gebeugt fixieren, Brust raus.',
   'Hände in einem Bogen {path_de} zusammenführen.',
   'Kurz die Brust anspannen und langsam zurück in die Dehnung.'],
  ['Set the cable handles {height_en} and grab one in each hand.',
   'Step forward into a slight split stance, lean forward a little.',
   'Lock a slight elbow bend, chest up.',
   'Bring your hands together in an arc {path_en}.',
   'Squeeze your chest briefly and return slowly into the stretch.'],
  ['Arme ziehen statt im Bogen zu führen.', 'Schultern rollen nach vorn.'],
  ['Pulling with the arms instead of moving in an arc.', 'Shoulders rolling forward.'],
  ['Langsame Rückbewegung bringt mehr als schweres Gewicht.'], ['A slow return beats heavy weight.'])
T('machine_fly',
  ['Sitz so einstellen, dass die Griffe auf Brusthöhe sind.',
   'Rücken an die Lehne, Griffe mit leicht gebeugten Armen fassen.',
   'Arme vor der Brust zusammenführen.',
   'Kurz halten und die Brust anspannen.',
   'Langsam zurück, bis du eine Dehnung spürst.'],
  ['Adjust the seat so the handles are at chest height.',
   'Back against the pad, grab the handles with slightly bent arms.',
   'Bring your arms together in front of your chest.',
   'Hold briefly and squeeze your chest.',
   'Return slowly until you feel a stretch.'],
  ['Gewicht schlägt am Ende der Bewegung an.', 'Kopf und Schultern lösen sich von der Lehne.'],
  ['Letting the weight stack slam at the end.', 'Head and shoulders leave the backrest.'],
  ['Ideal, um die Brust ohne Trizeps zu ermüden.'], ['Great for fatiguing the chest without the triceps.'])
T('machine_press',
  ['Sitz so einstellen, dass die Griffe auf {height_de} sind.',
   'Rücken an die Lehne, Schulterblätter zurück.',
   'Griffe nach vorn drücken, bis die Arme fast gestreckt sind.',
   'Kontrolliert zurückführen, bis du eine Dehnung in der Brust spürst.'],
  ['Adjust the seat so the handles are at {height_en}.',
   'Back against the pad, shoulder blades pulled back.',
   'Press the handles forward until your arms are almost straight.',
   'Return under control until you feel a stretch in your chest.'],
  ['Schultern kommen nach vorn.', 'Ellbogen am Ende durchgedrückt.'],
  ['Shoulders coming forward.', 'Locking out the elbows hard at the end.'],
  ['Gut für saubere Wiederholungen bis kurz vor dem Muskelversagen.'], ['Good for clean reps close to failure.'])
T('pushup',
  ['{hands_de}',
   'Körper von Kopf bis Ferse in eine gerade Linie bringen, Bauch und Gesäß anspannen.',
   'Brust kontrolliert Richtung Boden absenken, Ellbogen etwa 45° vom Körper.',
   'Kurz vor dem Boden stoppen.',
   'Kraftvoll hochdrücken, bis die Arme gestreckt sind.'],
  ['{hands_en}',
   'Form a straight line from head to heels, brace your abs and glutes.',
   'Lower your chest toward the floor under control, elbows about 45° from your body.',
   'Stop just above the floor.',
   'Push back up powerfully until your arms are straight.'],
  ['Hüfte hängt durch.', 'Kopf fällt nach vorn.', 'Nur halbe Bewegung.'],
  ['Sagging hips.', 'Head dropping forward.', 'Only doing half reps.'],
  ['{tip_de}'], ['{tip_en}'], 'std')
T('dips',
  ['Auf den Barren stützen, Arme gestreckt, Schultern tief.',
   '{lean_de}',
   'Ellbogen beugen und den Körper absenken, bis die Oberarme etwa parallel zum Boden sind.',
   'Kraftvoll hochdrücken, bis die Arme gestreckt sind.'],
  ['Support yourself on the bars, arms straight, shoulders down.',
   '{lean_en}',
   'Bend your elbows and lower until your upper arms are about parallel to the floor.',
   'Press back up powerfully until your arms are straight.'],
  ['Schultern ziehen hoch zu den Ohren.', 'Zu tief absenken bei Schulterbeschwerden.', 'Schwung aus den Beinen.'],
  ['Shoulders shrugging up to the ears.', 'Going too deep with shoulder issues.', 'Swinging with the legs.'],
  ['Wenn es zu schwer ist: mit Band oder Maschine unterstützen.'], ['If it is too hard, use a band or the assisted machine.'])
T('svend',
  ['Zwei Hantelscheiben flach zwischen den Handflächen vor der Brust zusammendrücken.',
   'Aufrecht stehen, Rumpf fest.',
   'Scheiben langsam nach vorn wegdrücken, dabei weiter fest zusammenpressen.',
   'Kurz halten und zurück zur Brust führen.'],
  ['Squeeze two weight plates flat between your palms in front of your chest.',
   'Stand tall and brace your core.',
   'Press the plates slowly forward while squeezing them together hard.',
   'Hold briefly and bring them back to your chest.'],
  ['Druck zwischen den Händen lässt nach.', 'Hohlkreuz.'],
  ['Letting go of the squeeze between your hands.', 'Arching the lower back.'],
  ['Leichtes Gewicht reicht, der Druck macht die Übung.'], ['Light weight is enough, the squeeze does the work.'])
T('landmine_press',
  ['Ende der Langhantel in der Landmine sichern und das andere Ende auf Schulterhöhe halten.',
   'Schrittstellung, Rumpf fest, leicht nach vorn lehnen.',
   'Stange nach vorn oben drücken, bis {arm_de} gestreckt ist.',
   'Kontrolliert zurück zur Schulter führen.'],
  ['Secure one end of the barbell in a landmine and hold the other end at shoulder height.',
   'Take a split stance, brace, lean slightly forward.',
   'Press the bar up and forward until {arm_en} is straight.',
   'Bring it back to your shoulder under control.'],
  ['Hohlkreuz beim Drücken.', 'Schulter zieht hoch.'],
  ['Arching the lower back while pressing.', 'Shrugging the shoulder.'],
  ['Schulterfreundliche Alternative zum Überkopfdrücken.'], ['A shoulder-friendly alternative to overhead pressing.'])
T('pullover',
  ['Quer oder längs auf die Bank legen, eine Kurzhantel mit beiden Händen über der Brust halten.',
   'Ellbogen leicht gebeugt fixieren.',
   'Hantel in einem Bogen hinter den Kopf absenken, bis du eine Dehnung in Brust und Lat spürst.',
   'Im gleichen Bogen zurück über die Brust ziehen.'],
  ['Lie across or along the bench holding one dumbbell with both hands over your chest.',
   'Lock a slight bend in your elbows.',
   'Lower the dumbbell in an arc behind your head until you feel a stretch in chest and lats.',
   'Pull it back over your chest along the same arc.'],
  ['Ellbogen beugen und strecken, dann wird es eine Trizepsübung.', 'Rippen heben ab, starkes Hohlkreuz.'],
  ['Bending and extending the elbows, which turns it into a triceps exercise.', 'Ribs flaring with a big arch.'],
  ['Langsam in die Dehnung, nicht ruckartig.'], ['Move into the stretch slowly, not with a jerk.'])

C = 'chest'
G_BB = dict(grip_de='Stange etwas breiter als schulterbreit greifen und aus der Ablage heben.', grip_en='Grip the bar slightly wider than shoulder width and unrack it.')
G_DB = dict(grip_de='Kurzhanteln über der Brust halten, Handflächen Richtung Füße.', grip_en='Hold the dumbbells over your chest, palms facing your feet.')
G_SM = dict(grip_de='Stange der Multipresse etwas breiter als schulterbreit greifen und ausklinken.', grip_en='Grip the Smith bar slightly wider than shoulder width and unhook it.')
X(C, 'barbell-bench-press', 'Bankdrücken (Langhantel)', 'Barbell Bench Press', ['Bankdrücken', 'Bench Press', 'Flachbankdrücken', 'LH Bankdrücken'], 'strength', 'compound', 'push', ['chest'], ['triceps', 'front_delts'], ['barbell', 'bench', 'rack'], 2, 'weight_reps', 4, [5, 10], ('horizontal_press', {'pos': 'bench', 'prop': 'barbell'}), 'bench_press', sub=G_BB)
X(C, 'dumbbell-bench-press', 'Bankdrücken (Kurzhantel)', 'Dumbbell Bench Press', ['KH Bankdrücken', 'DB Bench Press', 'Kurzhantel Bankdrücken'], 'strength', 'compound', 'push', ['chest'], ['triceps', 'front_delts'], ['dumbbell', 'bench'], 1, 'weight_reps', 3, [8, 12], ('horizontal_press', {'pos': 'bench', 'prop': 'dumbbell'}), 'bench_press', var='barbell-bench-press', sub=G_DB)
X(C, 'barbell-incline-bench-press', 'Schrägbankdrücken (Langhantel)', 'Incline Barbell Bench Press', ['Schrägbankdrücken', 'Incline Bench Press', 'LH Schrägbank'], 'strength', 'compound', 'push', ['upper_chest', 'chest'], ['front_delts', 'triceps'], ['barbell', 'incline_bench', 'rack'], 2, 'weight_reps', 4, [6, 10], ('horizontal_press', {'pos': 'incline', 'prop': 'barbell'}), 'incline_press', var='barbell-bench-press', sub=G_BB)
X(C, 'dumbbell-incline-bench-press', 'Schrägbankdrücken (Kurzhantel)', 'Incline Dumbbell Bench Press', ['Schrägbankdrücken (KH)', 'Incline DB Press', 'KH Schrägbankdrücken'], 'strength', 'compound', 'push', ['upper_chest', 'chest'], ['front_delts', 'triceps'], ['dumbbell', 'incline_bench'], 1, 'weight_reps', 3, [8, 12], ('horizontal_press', {'pos': 'incline', 'prop': 'dumbbell'}), 'incline_press', var='barbell-incline-bench-press', sub=G_DB)
X(C, 'barbell-decline-bench-press', 'Negativbankdrücken (Langhantel)', 'Decline Barbell Bench Press', ['Negativbankdrücken', 'Decline Bench Press'], 'strength', 'compound', 'push', ['chest'], ['triceps', 'front_delts'], ['barbell', 'bench', 'rack'], 2, 'weight_reps', 3, [6, 10], ('horizontal_press', {'pos': 'decline', 'prop': 'barbell'}), 'decline_press', var='barbell-bench-press', sub=G_BB)
X(C, 'dumbbell-decline-bench-press', 'Negativbankdrücken (Kurzhantel)', 'Decline Dumbbell Bench Press', ['Decline DB Press', 'KH Negativbankdrücken'], 'strength', 'compound', 'push', ['chest'], ['triceps', 'front_delts'], ['dumbbell', 'bench'], 2, 'weight_reps', 3, [8, 12], ('horizontal_press', {'pos': 'decline', 'prop': 'dumbbell'}), 'decline_press', var='barbell-decline-bench-press', sub=G_DB)
X(C, 'dumbbell-fly', 'Fliegende (Kurzhantel, flach)', 'Dumbbell Fly', ['Fliegende', 'Flys', 'Chest Fly', 'Kurzhantel Fliegende'], 'strength', 'isolation', 'push', ['chest'], ['front_delts'], ['dumbbell', 'bench'], 1, 'weight_reps', 3, [10, 15], ('fly', {'pos': 'bench'}), 'db_fly')
X(C, 'incline-dumbbell-fly', 'Fliegende (Kurzhantel, schräg)', 'Incline Dumbbell Fly', ['Schrägbank Fliegende', 'Incline Fly'], 'strength', 'isolation', 'push', ['upper_chest', 'chest'], ['front_delts'], ['dumbbell', 'incline_bench'], 1, 'weight_reps', 3, [10, 15], ('fly', {'pos': 'incline'}), 'db_fly', var='dumbbell-fly')
X(C, 'cable-crossover-high-to-low', 'Kabel-Crossover (hoch → tief)', 'Cable Crossover (High to Low)', ['Kabelzug Crossover', 'Cable Crossover', 'Kabelziehen'], 'strength', 'isolation', 'push', ['chest'], ['front_delts'], ['cable'], 1, 'weight_reps', 3, [10, 15], ('fly', {'pos': 'cable_high'}), 'cable_fly', sub=dict(height_de='oben', height_en='high', path_de='nach unten vor die Hüfte', path_en='down in front of your hips'))
X(C, 'cable-crossover-low-to-high', 'Kabel-Crossover (tief → hoch)', 'Cable Crossover (Low to High)', ['Low to High Fly', 'Kabel Fliegende von unten'], 'strength', 'isolation', 'push', ['upper_chest'], ['front_delts'], ['cable'], 1, 'weight_reps', 3, [10, 15], ('fly', {'pos': 'cable_low'}), 'cable_fly', var='cable-crossover-high-to-low', sub=dict(height_de='unten', height_en='low', path_de='nach oben auf Kinnhöhe', path_en='up to chin height'))
X(C, 'cable-fly-mid', 'Kabel-Fliegende (mittig)', 'Mid Cable Fly', ['Cable Fly', 'Kabel Fliegende'], 'strength', 'isolation', 'push', ['chest'], ['front_delts'], ['cable'], 1, 'weight_reps', 3, [10, 15], ('fly', {'pos': 'cable_mid'}), 'cable_fly', var='cable-crossover-high-to-low', sub=dict(height_de='auf Brusthöhe', height_en='at chest height', path_de='waagerecht vor der Brust', path_en='horizontally in front of your chest'))
X(C, 'pec-deck', 'Butterfly-Maschine', 'Pec Deck Machine', ['Butterfly', 'Pec Deck', 'Butterfly Maschine'], 'strength', 'isolation', 'push', ['chest'], ['front_delts'], ['machine'], 1, 'weight_reps', 3, [10, 15], ('fly', {'pos': 'machine'}), 'machine_fly')
X(C, 'machine-chest-press', 'Brustpresse (Maschine)', 'Machine Chest Press', ['Brustpresse', 'Chest Press'], 'strength', 'compound', 'push', ['chest'], ['triceps', 'front_delts'], ['machine'], 1, 'weight_reps', 3, [8, 12], ('horizontal_press', {'pos': 'machine'}), 'machine_press', sub=dict(height_de='Brusthöhe', height_en='chest height'))
X(C, 'machine-incline-chest-press', 'Schrägbank-Brustpresse (Maschine)', 'Incline Machine Chest Press', ['Incline Chest Press', 'Schräge Brustpresse'], 'strength', 'compound', 'push', ['upper_chest', 'chest'], ['front_delts', 'triceps'], ['machine'], 1, 'weight_reps', 3, [8, 12], ('horizontal_press', {'pos': 'machine_incline'}), 'machine_press', var='machine-chest-press', sub=dict(height_de='Höhe der oberen Brust', height_en='upper chest height'))
X(C, 'smith-machine-bench-press', 'Bankdrücken (Multipresse)', 'Smith Machine Bench Press', ['Smith Bankdrücken', 'Multipresse Bankdrücken'], 'strength', 'compound', 'push', ['chest'], ['triceps', 'front_delts'], ['smith_machine', 'bench'], 1, 'weight_reps', 3, [8, 12], ('horizontal_press', {'pos': 'bench', 'prop': 'smith'}), 'bench_press', var='barbell-bench-press', sub=G_SM)
X(C, 'smith-machine-incline-press', 'Schrägbankdrücken (Multipresse)', 'Smith Machine Incline Press', ['Smith Schrägbank', 'Multipresse Schrägbankdrücken'], 'strength', 'compound', 'push', ['upper_chest', 'chest'], ['front_delts', 'triceps'], ['smith_machine', 'incline_bench'], 1, 'weight_reps', 3, [8, 12], ('horizontal_press', {'pos': 'incline', 'prop': 'smith'}), 'incline_press', var='barbell-incline-bench-press', sub=G_SM)
PU = dict(hands_de='Hände etwas breiter als schulterbreit aufsetzen, Füße zusammen.', hands_en='Place your hands slightly wider than shoulder width, feet together.', tip_de='Zu schwer? Mit Knien am Boden oder Händen erhöht beginnen.', tip_en='Too hard? Start on your knees or with your hands elevated.')
X(C, 'push-up', 'Liegestütz', 'Push-up', ['Liegestütze', 'Pushups', 'Push Up'], 'calisthenics', 'compound', 'push', ['chest'], ['triceps', 'front_delts', 'abs'], ['none'], 1, 'reps', 3, [8, 20], ('horizontal_press', {'pos': 'pushup'}), 'pushup', sub=PU)
X(C, 'close-grip-push-up', 'Liegestütz eng', 'Close-Grip Push-up', ['Enge Liegestütze', 'Narrow Push-up'], 'calisthenics', 'compound', 'push', ['triceps', 'chest'], ['front_delts'], ['none'], 1, 'reps', 3, [8, 15], ('horizontal_press', {'pos': 'pushup', 'grip': 'close'}), 'pushup', var='push-up', sub=dict(PU, hands_de='Hände schulterbreit unter den Schultern aufsetzen, Ellbogen eng am Körper.', hands_en='Place your hands shoulder-width under your shoulders, elbows close to your body.'))
X(C, 'wide-push-up', 'Liegestütz breit', 'Wide Push-up', ['Breite Liegestütze', 'Wide Grip Push-up'], 'calisthenics', 'compound', 'push', ['chest'], ['front_delts', 'triceps'], ['none'], 1, 'reps', 3, [8, 15], ('horizontal_press', {'pos': 'pushup', 'grip': 'wide'}), 'pushup', var='push-up', sub=dict(PU, hands_de='Hände deutlich breiter als schulterbreit aufsetzen, Finger leicht nach außen.', hands_en='Place your hands well outside shoulder width, fingers turned slightly out.'))
X(C, 'incline-push-up', 'Schräger Liegestütz (Hände erhöht)', 'Incline Push-up', ['Erhöhte Liegestütze', 'Incline Pushup'], 'calisthenics', 'compound', 'push', ['chest'], ['triceps', 'front_delts'], ['box'], 1, 'reps', 3, [10, 20], ('horizontal_press', {'pos': 'pushup_incline'}), 'pushup', var='push-up', sub=dict(PU, hands_de='Hände schulterbreit auf eine Bank oder Box setzen, Füße nach hinten.', hands_en='Place your hands shoulder-width on a bench or box and walk your feet back.', tip_de='Je höher die Hände, desto leichter die Übung.', tip_en='The higher your hands, the easier it gets.'))
X(C, 'decline-push-up', 'Negativ-Liegestütz (Füße erhöht)', 'Decline Push-up', ['Füße erhöht Liegestütz', 'Decline Pushup'], 'calisthenics', 'compound', 'push', ['upper_chest', 'chest'], ['front_delts', 'triceps'], ['box'], 2, 'reps', 3, [8, 15], ('horizontal_press', {'pos': 'pushup_decline'}), 'pushup', var='push-up', sub=dict(PU, hands_de='Füße auf eine Bank oder Box legen, Hände schulterbreit am Boden.', hands_en='Put your feet on a bench or box, hands shoulder-width on the floor.', tip_de='Höhere Füße verlagern die Last stärker auf Schultern und obere Brust.', tip_en='Higher feet shift more load to the shoulders and upper chest.'))
X(C, 'diamond-push-up', 'Diamant-Liegestütz', 'Diamond Push-up', ['Diamond Pushup', 'Diamant Liegestütze'], 'calisthenics', 'compound', 'push', ['triceps'], ['chest', 'front_delts'], ['none'], 2, 'reps', 3, [6, 15], ('horizontal_press', {'pos': 'pushup', 'grip': 'close'}), 'pushup', var='push-up', sub=dict(PU, hands_de='Daumen und Zeigefinger unter der Brust zu einer Raute zusammenlegen.', hands_en='Form a diamond with your thumbs and index fingers under your chest.'))
X(C, 'chest-dip', 'Dips (Brustfokus)', 'Chest Dip', ['Dips', 'Brust Dips', 'Barrenstütz'], 'calisthenics', 'compound', 'push', ['chest'], ['triceps', 'front_delts'], ['dip_bars'], 2, 'reps', 3, [6, 12], ('horizontal_press', {'pos': 'dip', 'focus': 'chest'}), 'dips', sub=dict(lean_de='Oberkörper deutlich nach vorn neigen, Knie leicht gebeugt.', lean_en='Lean your torso clearly forward, knees slightly bent.'))
X(C, 'svend-press', 'Svend Press', 'Svend Press', ['Plate Press', 'Scheibendrücken'], 'strength', 'isolation', 'push', ['chest'], ['front_delts'], ['none'], 1, 'weight_reps', 3, [12, 15], ('horizontal_press', {'pos': 'svend'}), 'svend')
X(C, 'landmine-press', 'Landmine Press', 'Landmine Press', ['Landmine Drücken'], 'strength', 'compound', 'push', ['upper_chest', 'front_delts'], ['triceps'], ['barbell', 'landmine'], 1, 'weight_reps', 3, [8, 12], ('horizontal_press', {'pos': 'landmine'}), 'landmine_press', sub=dict(arm_de='der Arm', arm_en='your arm'))
X(C, 'barbell-floor-press', 'Floor Press', 'Barbell Floor Press', ['Bodendrücken', 'Floor Press'], 'strength', 'compound', 'push', ['chest', 'triceps'], ['front_delts'], ['barbell'], 2, 'weight_reps', 4, [5, 10], ('horizontal_press', {'pos': 'floor', 'prop': 'barbell'}), 'bench_press', var='barbell-bench-press', sub=dict(grip_de='Am Boden liegen, Knie gebeugt, Stange etwas breiter als schulterbreit greifen.', grip_en='Lie on the floor, knees bent, grip the bar slightly wider than shoulder width.'))
X(C, 'dumbbell-pullover', 'Pullover (Kurzhantel)', 'Dumbbell Pullover', ['Pullover', 'Überzüge'], 'strength', 'isolation', 'pull', ['chest', 'lats'], ['triceps'], ['dumbbell', 'bench'], 2, 'weight_reps', 3, [10, 12], ('pullover', {}), 'pullover')

# ============================== RÜCKEN ==============================
T('pullup',
  ['An die Stange hängen, {grip_de}',
   'Schultern aktiv nach unten ziehen, Rumpf anspannen.',
   'Brust zur Stange ziehen, Ellbogen Richtung Hüfte führen.',
   'Oben das Kinn über die Stange bringen.',
   'Kontrolliert ablassen, bis die Arme fast gestreckt sind.'],
  ['Hang from the bar, {grip_en}',
   'Pull your shoulders down actively and brace your core.',
   'Pull your chest toward the bar, driving your elbows toward your hips.',
   'Get your chin over the bar at the top.',
   'Lower under control until your arms are almost straight.'],
  ['Schwung aus den Beinen.', 'Nur halbe Wiederholungen.', 'Schultern bleiben oben bei den Ohren.'],
  ['Kipping with the legs.', 'Only doing half reps.', 'Shoulders stuck up by the ears.'],
  ['{tip_de}'], ['{tip_en}'], 'pull')
T('lat_pulldown',
  ['Oberschenkel unter das Polster klemmen, {grip_de}',
   'Leicht zurücklehnen, Brust raus.',
   'Griff zur oberen Brust ziehen, Ellbogen nach unten und hinten.',
   'Kurz halten und die Schulterblätter zusammendrücken.',
   'Langsam nach oben zurück, bis die Arme gestreckt sind.'],
  ['Lock your thighs under the pad, {grip_en}',
   'Lean back slightly, chest up.',
   'Pull the handle to your upper chest, elbows down and back.',
   'Hold briefly and squeeze your shoulder blades.',
   'Return slowly until your arms are straight.'],
  ['Stark nach hinten fallen und mit Schwung ziehen.', 'Griff hinter den Nacken ziehen.', 'Schultern ziehen hoch.'],
  ['Leaning way back and using momentum.', 'Pulling behind the neck.', 'Shrugging the shoulders.'],
  ['Denke daran, die Ellbogen in die Hosentaschen zu ziehen.'], ['Think of driving your elbows into your back pockets.'], 'pull')
T('bent_row',
  ['Hüftbreit stehen, {grip_de}',
   'Knie leicht beugen, Oberkörper mit geradem Rücken auf etwa {angle_de} vorneigen.',
   'Gewicht zum unteren Bauch ziehen, Ellbogen nah am Körper.',
   'Oben die Schulterblätter zusammendrücken.',
   'Kontrolliert ablassen, bis die Arme gestreckt sind.'],
  ['Stand hip-width apart, {grip_en}',
   'Bend your knees slightly and hinge forward with a flat back to about {angle_en}.',
   'Pull the weight to your lower stomach, elbows close to your body.',
   'Squeeze your shoulder blades together at the top.',
   'Lower under control until your arms are straight.'],
  ['Runder Rücken.', 'Oberkörper richtet sich beim Ziehen auf.', 'Ziehen nur mit den Armen.'],
  ['Rounded back.', 'Standing up while pulling.', 'Pulling with the arms only.'],
  ['Oberkörperwinkel über alle Wiederholungen gleich halten.'], ['Keep the same torso angle for every rep.'], 'pull')
T('one_arm_row',
  ['Ein Knie und dieselbe Hand auf die Bank stützen, Rücken gerade.',
   'Kurzhantel mit der freien Hand greifen, Arm hängt gestreckt.',
   'Hantel zur Hüfte ziehen, Ellbogen nah am Körper.',
   'Oben kurz halten.',
   'Langsam ablassen und die Schulter etwas nach unten dehnen lassen.'],
  ['Place one knee and the same hand on the bench, back flat.',
   'Grab the dumbbell with the free hand, arm hanging straight.',
   'Pull the dumbbell to your hip, elbow close to your body.',
   'Hold briefly at the top.',
   'Lower slowly and let your shoulder stretch down a little.'],
  ['Oberkörper dreht sich mit auf.', 'Ellbogen geht weit nach außen.'],
  ['Twisting the torso open.', 'Elbow flaring far out.'],
  ['Ziehe die Hantel in einem leichten Bogen Richtung Hosentasche.'], ['Pull the dumbbell in a slight arc toward your pocket.'], 'pull')
T('seated_row',
  ['Aufrecht hinsetzen, Füße an die Platte, Knie leicht gebeugt.',
   '{grip_de}',
   'Griff zum Bauch ziehen, Brust raus, Schulterblätter zusammen.',
   'Kurz halten.',
   'Arme kontrolliert nach vorn strecken und die Schultern leicht mitgehen lassen.'],
  ['Sit upright, feet on the platform, knees slightly bent.',
   '{grip_en}',
   'Pull the handle to your stomach, chest up, shoulder blades together.',
   'Hold briefly.',
   'Extend your arms forward under control and let your shoulders follow a little.'],
  ['Mit dem ganzen Oberkörper nach hinten schwingen.', 'Runder Rücken in der Dehnung.'],
  ['Swinging the whole torso back.', 'Rounding the back in the stretch.'],
  ['Der Oberkörper bewegt sich nur wenig, die Arbeit machen die Arme und der Rücken.'], ['Your torso moves only a little, your back and arms do the work.'], 'pull')
T('deadlift',
  ['{stance_de}',
   'Stange mit gestreckten Armen greifen, Schienbeine nah an der Stange.',
   'Hüfte senken, Brust raus, Rücken gerade, tief in den Bauch atmen.',
   'Stange vom Boden drücken, indem du die Beine streckst, Stange bleibt nah am Körper.',
   'Oben Hüfte vollständig strecken und Gesäß anspannen.',
   'Kontrolliert mit geradem Rücken wieder absetzen.'],
  ['{stance_en}',
   'Grip the bar with straight arms, shins close to the bar.',
   'Drop your hips, chest up, flat back, take a deep belly breath.',
   'Push the floor away with your legs, keeping the bar close to your body.',
   'Fully extend your hips at the top and squeeze your glutes.',
   'Lower it back down with a flat back under control.'],
  ['Runder Rücken.', 'Hüfte schießt zuerst hoch.', 'Stange wandert vom Körper weg.', 'Oben ins Hohlkreuz überstrecken.'],
  ['Rounded back.', 'Hips shooting up first.', 'Bar drifting away from the body.', 'Hyperextending at the top.'],
  ['Spanne vor dem Zug die Arme an, als wolltest du die Stange verbiegen.'], ['Before pulling, tense your arms as if bending the bar.'], 'brace')
T('rdl',
  ['Aufrecht mit dem Gewicht vor den Oberschenkeln stehen, Knie leicht gebeugt.',
   'Hüfte nach hinten schieben, Oberkörper mit geradem Rücken nach vorn neigen.',
   'Gewicht nah an den Beinen nach unten gleiten lassen, bis du eine deutliche Dehnung hinten im Oberschenkel spürst.',
   'Hüfte nach vorn schieben und aufrichten.',
   'Oben das Gesäß anspannen.'],
  ['Stand tall with the weight in front of your thighs, knees slightly bent.',
   'Push your hips back and hinge forward with a flat back.',
   'Slide the weight down close to your legs until you feel a strong stretch in your hamstrings.',
   'Drive your hips forward and stand up.',
   'Squeeze your glutes at the top.'],
  ['Knie werden zu stark gebeugt, dann wird es eine Kniebeuge.', 'Runder Rücken.', 'Gewicht weit weg vom Körper.'],
  ['Bending the knees too much so it becomes a squat.', 'Rounded back.', 'Weight far from the body.'],
  ['Gehe nur so tief, wie dein Rücken gerade bleibt.'], ['Only go as low as your back stays flat.'], 'brace')
T('good_morning',
  ['Langhantel wie bei der Kniebeuge auf den oberen Rücken legen.',
   'Füße hüftbreit, Knie leicht gebeugt, Rumpf fest.',
   'Hüfte nach hinten schieben und den Oberkörper mit geradem Rücken nach vorn neigen.',
   'Bis knapp über waagerecht oder bis zur Dehnung hinten im Oberschenkel gehen.',
   'Hüfte nach vorn schieben und aufrichten.'],
  ['Place the barbell on your upper back like for a squat.',
   'Feet hip-width, knees slightly bent, core braced.',
   'Push your hips back and lean forward with a flat back.',
   'Go to just above horizontal or until you feel the hamstring stretch.',
   'Drive your hips forward and stand up.'],
  ['Runder Rücken.', 'Zu schweres Gewicht.'],
  ['Rounded back.', 'Going too heavy.'],
  ['Leicht beginnen, die Übung ist anspruchsvoller als sie aussieht.'], ['Start light, it is harder than it looks.'], 'brace')
T('hyperextension',
  ['Hüfte so einstellen, dass die Hüftknochen knapp über dem Polster liegen, Füße fixiert.',
   'Arme vor der Brust kreuzen.',
   'Oberkörper mit geradem Rücken kontrolliert nach unten sinken lassen.',
   'Über Gesäß und Rückenstrecker hochkommen, bis der Körper eine Linie bildet.'],
  ['Set the pad so your hip bones are just above it, feet locked in.',
   'Cross your arms over your chest.',
   'Lower your torso with a flat back under control.',
   'Rise using your glutes and lower back until your body forms a straight line.'],
  ['Oben stark ins Hohlkreuz überstrecken.', 'Schwung von unten.'],
  ['Hyperextending hard at the top.', 'Bouncing from the bottom.'],
  ['Mit einer Hantelscheibe vor der Brust wird es schwerer.'], ['Hold a plate on your chest to make it harder.'], 'core')
T('reverse_hyper',
  ['Mit dem Oberkörper bäuchlings auf das Polster legen, Hüfte an der Kante, Griffe festhalten.',
   'Beine hängen gestreckt nach unten.',
   'Beine mit angespanntem Gesäß nach hinten oben anheben, bis sie etwa waagerecht sind.',
   'Kontrolliert wieder absenken.'],
  ['Lie face down with your torso on the pad, hips at the edge, holding the handles.',
   'Let your legs hang straight down.',
   'Raise your legs back and up with tight glutes until about horizontal.',
   'Lower them under control.'],
  ['Beine mit Schwung hochschleudern.', 'Überstrecken im unteren Rücken.'],
  ['Swinging the legs up with momentum.', 'Overarching the lower back.'],
  ['Geht auch auf einer hohen Bank ohne Spezialgerät.'], ['Works on a high bench without a special machine.'], 'core')
T('shrug',
  ['Aufrecht stehen, {grip_de}',
   'Arme bleiben gestreckt.',
   'Schultern gerade nach oben Richtung Ohren ziehen.',
   'Oben kurz halten.',
   'Langsam ganz nach unten sinken lassen.'],
  ['Stand tall, {grip_en}',
   'Keep your arms straight.',
   'Shrug your shoulders straight up toward your ears.',
   'Hold briefly at the top.',
   'Lower slowly all the way down.'],
  ['Schultern kreisen.', 'Arme beugen und mitziehen.'],
  ['Rolling the shoulders.', 'Bending the arms to help.'],
  ['Kurze Pause oben bringt mehr als viel Gewicht.'], ['A short pause at the top beats more weight.'])
T('face_pull',
  ['Seilgriff am Kabel auf Kopfhöhe oder etwas höher einstellen.',
   'Seil mit Daumen nach hinten greifen und einen Schritt zurückgehen.',
   'Seil Richtung Gesicht ziehen, Ellbogen hoch und nach außen.',
   'Am Ende die Hände nach außen drehen, als würdest du einen Doppelbizeps zeigen.',
   'Kontrolliert zurück.'],
  ['Set the rope attachment at head height or slightly above.',
   'Grip the rope with thumbs pointing back and step back.',
   'Pull the rope toward your face, elbows high and wide.',
   'At the end, rotate your hands out as if doing a double biceps pose.',
   'Return under control.'],
  ['Zu schweres Gewicht, dann wird es Rudern.', 'Ellbogen fallen nach unten.'],
  ['Too heavy, so it turns into a row.', 'Elbows dropping.'],
  ['Ideal als Ausgleich zu viel Drückarbeit.'], ['Great to balance lots of pressing.'], 'pull')
T('straight_arm_pulldown',
  ['Stange oder Seil am oberen Kabel greifen, einen Schritt zurück.',
   'Hüfte leicht beugen, Oberkörper etwas vorgeneigt, Arme fast gestreckt.',
   'Griff in einem Bogen bis zu den Oberschenkeln ziehen.',
   'Unten den Lat anspannen.',
   'Kontrolliert nach oben zurückführen.'],
  ['Grab a bar or rope on the high cable and step back.',
   'Hinge slightly, lean forward a little, arms almost straight.',
   'Pull the handle in an arc down to your thighs.',
   'Squeeze your lats at the bottom.',
   'Return to the top under control.'],
  ['Ellbogen beugen, dann wird es ein Pushdown.', 'Oberkörper schwingt mit.'],
  ['Bending the elbows, which turns it into a pushdown.', 'Swinging the torso.'],
  ['Gute Übung, um den Lat vor Klimmzügen zu aktivieren.'], ['Good for waking up the lats before pull-ups.'], 'pull')
T('inverted_row',
  ['Unter eine hüfthohe Stange legen und sie etwa schulterbreit greifen.',
   'Körper von Kopf bis Ferse gerade, Fersen am Boden.',
   'Brust zur Stange ziehen, Schulterblätter zusammen.',
   'Kontrolliert ablassen, bis die Arme gestreckt sind.'],
  ['Lie under a bar set at hip height and grip it about shoulder-width.',
   'Keep your body straight from head to heels, heels on the floor.',
   'Pull your chest to the bar, shoulder blades together.',
   'Lower under control until your arms are straight.'],
  ['Hüfte hängt durch.', 'Kinn zur Stange strecken statt die Brust.'],
  ['Sagging hips.', 'Reaching with the chin instead of the chest.'],
  ['Je waagerechter der Körper, desto schwerer.'], ['The more horizontal your body, the harder it gets.'], 'pull')
T('superman',
  ['Bäuchlings auf den Boden legen, Arme nach vorn gestreckt.',
   'Blick zum Boden, Nacken lang.',
   'Arme, Brust und Beine gleichzeitig leicht vom Boden abheben.',
   'Zwei Sekunden halten.',
   'Langsam wieder ablegen.'],
  ['Lie face down with your arms stretched forward.',
   'Look at the floor, keep your neck long.',
   'Lift your arms, chest and legs off the floor at the same time.',
   'Hold for two seconds.',
   'Lower slowly.'],
  ['Kopf in den Nacken legen.', 'Mit Schwung hochreißen.'],
  ['Cranking the head back.', 'Jerking up with momentum.'],
  ['Kleine Bewegung, volle Spannung.'], ['Small movement, full tension.'], 'core')

B = 'back'
PUT = dict(tip_de='Zu schwer? Mit Band oder an der Klimmzugmaschine beginnen.', tip_en='Too hard? Start with a band or on the assisted machine.')
X(B, 'pull-up', 'Klimmzug (Obergriff)', 'Pull-up', ['Klimmzüge', 'Klimmzug', 'Pullup', 'Pull Up'], 'calisthenics', 'compound', 'pull', ['lats'], ['biceps', 'upper_back', 'rear_delts'], ['pullup_bar'], 2, 'reps', 3, [5, 12], ('vertical_pull', {'pos': 'pullup'}), 'pullup', sub=dict(PUT, grip_de='Obergriff etwas breiter als schulterbreit.', grip_en='overhand grip slightly wider than shoulder width.'))
X(B, 'chin-up', 'Klimmzug (Untergriff / Chin-up)', 'Chin-up', ['Chin-up', 'Chinups', 'Untergriff Klimmzug'], 'calisthenics', 'compound', 'pull', ['lats', 'biceps'], ['upper_back'], ['pullup_bar'], 2, 'reps', 3, [5, 12], ('vertical_pull', {'pos': 'pullup'}), 'pullup', var='pull-up', sub=dict(PUT, grip_de='Untergriff etwa schulterbreit, Handflächen zu dir.', grip_en='underhand grip about shoulder width, palms facing you.'))
X(B, 'neutral-grip-pull-up', 'Klimmzug (neutraler Griff)', 'Neutral-Grip Pull-up', ['Hammergriff Klimmzug', 'Parallelgriff Klimmzug'], 'calisthenics', 'compound', 'pull', ['lats'], ['biceps', 'upper_back', 'forearms'], ['pullup_bar'], 2, 'reps', 3, [5, 12], ('vertical_pull', {'pos': 'pullup'}), 'pullup', var='pull-up', sub=dict(PUT, grip_de='parallele Griffe, Handflächen zueinander.', grip_en='parallel handles, palms facing each other.'))
X(B, 'assisted-pull-up', 'Klimmzug assistiert (Band/Maschine)', 'Assisted Pull-up', ['Unterstützte Klimmzüge', 'Klimmzugmaschine', 'Band Pull-up'], 'strength', 'compound', 'pull', ['lats'], ['biceps', 'upper_back'], ['resistance_band', 'pullup_bar'], 1, 'reps', 3, [6, 12], ('vertical_pull', {'pos': 'assisted'}), 'pullup', var='pull-up', sub=dict(grip_de='Fuß oder Knie im Band oder auf dem Polster der Maschine, Obergriff schulterbreit.', grip_en='foot or knee in the band or on the machine pad, overhand grip at shoulder width.', tip_de='Unterstützung von Woche zu Woche verringern.', tip_en='Reduce the assistance week by week.'))
LP = lambda d, e: dict(grip_de=d, grip_en=e)
X(B, 'lat-pulldown', 'Latzug (breit)', 'Lat Pulldown', ['Latzug', 'Lat Pulldown', 'Latziehen'], 'strength', 'compound', 'pull', ['lats'], ['biceps', 'upper_back', 'rear_delts'], ['cable', 'machine'], 1, 'weight_reps', 3, [8, 12], ('vertical_pull', {'pos': 'lat_pulldown'}), 'lat_pulldown', sub=LP('Stange breit im Obergriff fassen.', 'take a wide overhand grip on the bar.'))
X(B, 'close-grip-lat-pulldown', 'Latzug eng (V-Griff)', 'Close-Grip Lat Pulldown', ['Enger Latzug', 'V-Griff Latzug'], 'strength', 'compound', 'pull', ['lats'], ['biceps', 'upper_back'], ['cable', 'machine'], 1, 'weight_reps', 3, [8, 12], ('vertical_pull', {'pos': 'lat_pulldown', 'grip': 'close'}), 'lat_pulldown', var='lat-pulldown', sub=LP('V-Griff mit beiden Händen fassen, Handflächen zueinander.', 'grab the V-handle with both hands, palms facing each other.'))
X(B, 'underhand-lat-pulldown', 'Latzug Untergriff', 'Underhand Lat Pulldown', ['Reverse Grip Pulldown', 'Latzug Untergriff'], 'strength', 'compound', 'pull', ['lats', 'biceps'], ['upper_back'], ['cable', 'machine'], 1, 'weight_reps', 3, [8, 12], ('vertical_pull', {'pos': 'lat_pulldown', 'grip': 'close'}), 'lat_pulldown', var='lat-pulldown', sub=LP('Stange schulterbreit im Untergriff fassen.', 'take a shoulder-width underhand grip on the bar.'))
X(B, 'single-arm-lat-pulldown', 'Latzug einarmig', 'Single-Arm Lat Pulldown', ['Einarmiger Latzug'], 'strength', 'compound', 'pull', ['lats'], ['biceps'], ['cable', 'machine'], 1, 'weight_reps', 3, [10, 12], ('vertical_pull', {'pos': 'single_arm'}), 'lat_pulldown', uni=True, var='lat-pulldown', sub=LP('Einzelgriff mit einer Hand fassen.', 'grab a single handle with one hand.'))
BR = lambda gd, ge, ad, ae: dict(grip_de=gd, grip_en=ge, angle_de=ad, angle_en=ae)
X(B, 'barbell-bent-over-row', 'Langhantelrudern vorgebeugt', 'Barbell Bent-Over Row', ['Langhantelrudern', 'Rudern vorgebeugt', 'Barbell Row', 'Bent Over Row'], 'strength', 'compound', 'pull', ['lats', 'upper_back'], ['rear_delts', 'biceps', 'lower_back'], ['barbell'], 2, 'weight_reps', 4, [6, 10], ('horizontal_pull', {'pos': 'bent'}), 'bent_row', sub=BR('Langhantel schulterbreit im Obergriff greifen.', 'grip the barbell shoulder-width overhand.', '45°', '45°'))
X(B, 'pendlay-row', 'Pendlay Row', 'Pendlay Row', ['Pendlay Rudern'], 'strength', 'compound', 'pull', ['upper_back', 'lats'], ['rear_delts', 'biceps', 'lower_back'], ['barbell'], 3, 'weight_reps', 4, [5, 8], ('horizontal_pull', {'pos': 'pendlay'}), 'bent_row', var='barbell-bent-over-row', sub=BR('Langhantel liegt vor den Füßen, Obergriff etwas breiter als schulterbreit.', 'the bar rests in front of your feet, overhand grip slightly wider than shoulder width.', 'waagerecht, jede Wiederholung startet vom Boden', 'horizontal, every rep starts from the floor'))
X(B, 'one-arm-dumbbell-row', 'Kurzhantelrudern einarmig', 'One-Arm Dumbbell Row', ['Kurzhantelrudern', 'Einarmiges Rudern', 'DB Row'], 'strength', 'compound', 'pull', ['lats'], ['upper_back', 'rear_delts', 'biceps'], ['dumbbell', 'bench'], 1, 'weight_reps', 3, [8, 12], ('horizontal_pull', {'pos': 'one_arm'}), 'one_arm_row', uni=True)
X(B, 'chest-supported-dumbbell-row', 'Kurzhantelrudern beidarmig (Brust auf Schrägbank)', 'Chest-Supported Dumbbell Row', ['Brustgestütztes Rudern', 'Incline Row'], 'strength', 'compound', 'pull', ['upper_back', 'lats'], ['rear_delts', 'biceps'], ['dumbbell', 'incline_bench'], 1, 'weight_reps', 3, [8, 12], ('horizontal_pull', {'pos': 'chest_supported'}), 'bent_row', var='barbell-bent-over-row', sub=BR('mit der Brust auf die Schrägbank legen und je eine Kurzhantel greifen.', 'lie chest-down on an incline bench holding a dumbbell in each hand.', '45° (die Bank stützt dich)', '45° (the bench supports you)'))
X(B, 't-bar-row', 'T-Bar-Rudern', 'T-Bar Row', ['T-Bar Rudern', 'Landmine Row'], 'strength', 'compound', 'pull', ['upper_back', 'lats'], ['rear_delts', 'biceps', 'lower_back'], ['barbell', 'landmine'], 2, 'weight_reps', 4, [6, 10], ('horizontal_pull', {'pos': 't_bar'}), 'bent_row', var='barbell-bent-over-row', sub=BR('über die Stange stellen und den V-Griff unter den Scheiben greifen.', 'straddle the bar and grab the V-handle under the plates.', '45°', '45°'))
SR = lambda d, e: dict(grip_de=d, grip_en=e)
X(B, 'seated-cable-row', 'Kabelrudern sitzend (eng)', 'Seated Cable Row', ['Kabelrudern', 'Seated Row', 'Rudern am Kabel'], 'strength', 'compound', 'pull', ['lats', 'upper_back'], ['biceps', 'rear_delts'], ['cable'], 1, 'weight_reps', 3, [8, 12], ('horizontal_pull', {'pos': 'cable_seated'}), 'seated_row', sub=SR('V-Griff mit beiden Händen fassen.', 'Grab the V-handle with both hands.'))
X(B, 'wide-grip-seated-cable-row', 'Kabelrudern sitzend (breit)', 'Wide-Grip Seated Cable Row', ['Breites Kabelrudern'], 'strength', 'compound', 'pull', ['upper_back', 'rear_delts'], ['lats', 'biceps'], ['cable'], 1, 'weight_reps', 3, [10, 12], ('horizontal_pull', {'pos': 'cable_seated'}), 'seated_row', var='seated-cable-row', sub=SR('Breite Stange im Obergriff fassen, Ellbogen beim Ziehen weiter außen.', 'Take a wide overhand grip on the bar and keep your elbows wider as you pull.'))
X(B, 'chest-supported-machine-row', 'Rudermaschine (brustgestützt)', 'Chest-Supported Machine Row', ['Rudermaschine', 'Machine Row'], 'strength', 'compound', 'pull', ['upper_back', 'lats'], ['rear_delts', 'biceps'], ['machine'], 1, 'weight_reps', 3, [8, 12], ('horizontal_pull', {'pos': 'machine'}), 'seated_row', var='seated-cable-row', sub=SR('Brust an das Polster legen und die Griffe fassen.', 'Rest your chest on the pad and grab the handles.'))
X(B, 'meadows-row', 'Meadows Row', 'Meadows Row', ['Meadows Rudern'], 'strength', 'compound', 'pull', ['lats', 'upper_back'], ['rear_delts', 'biceps'], ['barbell', 'landmine'], 3, 'weight_reps', 3, [8, 12], ('horizontal_pull', {'pos': 'meadows'}), 'one_arm_row', uni=True, var='one-arm-dumbbell-row')
X(B, 'inverted-row', 'Inverted Row (Australian Pull-up)', 'Inverted Row', ['Australian Pull-up', 'Rudern am Körpergewicht', 'Körperrudern'], 'calisthenics', 'compound', 'pull', ['upper_back', 'lats'], ['biceps', 'rear_delts'], ['rack'], 1, 'reps', 3, [8, 15], ('horizontal_pull', {'pos': 'inverted'}), 'inverted_row')
X(B, 'straight-arm-pulldown', 'Straight-Arm Pulldown', 'Straight-Arm Pulldown', ['Überzüge am Kabel', 'Lat Pushdown'], 'strength', 'isolation', 'pull', ['lats'], ['triceps'], ['cable'], 1, 'weight_reps', 3, [12, 15], ('vertical_pull', {'pos': 'straight_arm'}), 'straight_arm_pulldown')
DL = lambda d, e: dict(stance_de=d, stance_en=e)
X(B, 'conventional-deadlift', 'Kreuzheben (konventionell)', 'Conventional Deadlift', ['Kreuzheben', 'Deadlift', 'Kreuzheben klassisch'], 'strength', 'compound', 'hinge', ['hamstrings', 'glutes', 'lower_back'], ['quads', 'traps', 'forearms', 'lats'], ['barbell'], 2, 'weight_reps', 4, [3, 6], ('hinge', {'style': 'deadlift'}), 'deadlift', sub=DL('Hüftbreit stehen, Stange über der Fußmitte.', 'Stand hip-width with the bar over your midfoot.'))
X(B, 'sumo-deadlift', 'Sumo-Kreuzheben', 'Sumo Deadlift', ['Sumo Deadlift', 'Sumo Kreuzheben'], 'strength', 'compound', 'hinge', ['glutes', 'quads', 'adductors'], ['hamstrings', 'lower_back', 'traps'], ['barbell'], 2, 'weight_reps', 4, [3, 6], ('hinge', {'style': 'sumo'}), 'deadlift', var='conventional-deadlift', sub=DL('Breit stehen, Zehen nach außen, Stange über der Fußmitte, Hände innerhalb der Knie.', 'Take a wide stance, toes out, bar over midfoot, hands inside your knees.'))
X(B, 'barbell-romanian-deadlift', 'Rumänisches Kreuzheben (Langhantel)', 'Barbell Romanian Deadlift', ['Rumänisches Kreuzheben', 'RDL', 'Romanian Deadlift'], 'strength', 'compound', 'hinge', ['hamstrings', 'glutes'], ['lower_back', 'forearms'], ['barbell'], 2, 'weight_reps', 3, [6, 10], ('hinge', {'style': 'rdl'}), 'rdl')
X(B, 'dumbbell-romanian-deadlift', 'Rumänisches Kreuzheben (Kurzhantel)', 'Dumbbell Romanian Deadlift', ['KH RDL', 'Dumbbell RDL'], 'strength', 'compound', 'hinge', ['hamstrings', 'glutes'], ['lower_back', 'forearms'], ['dumbbell'], 1, 'weight_reps', 3, [8, 12], ('hinge', {'style': 'rdl', 'prop': 'dumbbell'}), 'rdl', var='barbell-romanian-deadlift')
X(B, 'trap-bar-deadlift', 'Trap-Bar-Kreuzheben', 'Trap Bar Deadlift', ['Hex Bar Deadlift', 'Trap Bar Kreuzheben'], 'strength', 'compound', 'hinge', ['quads', 'glutes', 'hamstrings'], ['lower_back', 'traps', 'forearms'], ['trap_bar'], 1, 'weight_reps', 4, [4, 8], ('hinge', {'style': 'trap'}), 'deadlift', var='conventional-deadlift', sub=DL('In die Mitte der Trap Bar stellen, Füße hüftbreit, Griffe seitlich.', 'Stand in the middle of the trap bar, feet hip-width, handles at your sides.'))
X(B, 'rack-pull', 'Rack Pull', 'Rack Pull', ['Teilkreuzheben', 'Rack Pulls'], 'strength', 'compound', 'hinge', ['upper_back', 'glutes', 'traps'], ['hamstrings', 'lower_back', 'forearms'], ['barbell', 'rack'], 2, 'weight_reps', 3, [3, 6], ('hinge', {'style': 'rack_pull'}), 'deadlift', var='conventional-deadlift', sub=DL('Stange im Rack auf Kniehöhe ablegen, hüftbreit davorstellen.', 'Set the bar in the rack at knee height and stand hip-width in front of it.'))
X(B, 'good-morning', 'Good Morning', 'Good Morning', ['Guten Morgen', 'Good Mornings'], 'strength', 'compound', 'hinge', ['hamstrings', 'lower_back'], ['glutes'], ['barbell', 'rack'], 2, 'weight_reps', 3, [8, 10], ('hinge', {'style': 'good_morning'}), 'good_morning')
X(B, 'back-extension', 'Hyperextension / Rückenstrecker', 'Back Extension', ['Hyperextension', 'Rückenstrecker', 'Back Extension'], 'strength', 'compound', 'hinge', ['lower_back', 'glutes'], ['hamstrings'], ['machine'], 1, 'reps', 3, [10, 15], ('hyperextension', {'style': 'hyper'}), 'hyperextension')
X(B, 'reverse-hyperextension', 'Reverse Hyper', 'Reverse Hyperextension', ['Reverse Hyper', 'Umgekehrte Hyperextension'], 'strength', 'compound', 'hinge', ['glutes', 'lower_back'], ['hamstrings'], ['machine'], 2, 'reps', 3, [10, 15], ('hyperextension', {'style': 'reverse'}), 'reverse_hyper')
SH = lambda d, e: dict(grip_de=d, grip_en=e)
X(B, 'barbell-shrug', 'Shrugs (Langhantel)', 'Barbell Shrug', ['Shrugs', 'Schulterheben', 'Nackenheben'], 'strength', 'isolation', 'pull', ['traps'], ['forearms'], ['barbell'], 1, 'weight_reps', 3, [10, 15], ('raise', {'pos': 'shrug', 'prop': 'barbell'}), 'shrug', sub=SH('Langhantel schulterbreit vor den Oberschenkeln halten.', 'hold the barbell shoulder-width in front of your thighs.'))
X(B, 'dumbbell-shrug', 'Shrugs (Kurzhantel)', 'Dumbbell Shrug', ['KH Shrugs', 'Kurzhantel Schulterheben'], 'strength', 'isolation', 'pull', ['traps'], ['forearms'], ['dumbbell'], 1, 'weight_reps', 3, [10, 15], ('raise', {'pos': 'shrug', 'prop': 'dumbbell'}), 'shrug', var='barbell-shrug', sub=SH('je eine Kurzhantel seitlich neben dem Körper halten.', 'hold a dumbbell at each side.'))
X(B, 'cable-shrug', 'Shrugs (Kabel)', 'Cable Shrug', ['Kabel Shrugs'], 'strength', 'isolation', 'pull', ['traps'], ['forearms'], ['cable'], 1, 'weight_reps', 3, [12, 15], ('raise', {'pos': 'shrug', 'prop': 'cable'}), 'shrug', var='barbell-shrug', sub=SH('Stange am unteren Kabel schulterbreit halten.', 'hold a bar on the low cable at shoulder width.'))
X(B, 'face-pull', 'Face Pull', 'Face Pull', ['Face Pulls', 'Facepull'], 'strength', 'isolation', 'pull', ['rear_delts', 'upper_back'], ['traps'], ['cable'], 1, 'weight_reps', 3, [12, 20], ('horizontal_pull', {'pos': 'face_pull'}), 'face_pull')
X(B, 'superman', 'Superman', 'Superman', ['Superman Hold', 'Bauchlage Rückenheben'], 'strength', 'isolation', 'static', ['lower_back'], ['glutes', 'upper_back'], ['none'], 1, 'reps', 3, [10, 15], ('plank_hold', {'pos': 'superman'}), 'superman')
