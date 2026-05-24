"""
Generates a professional PDF: BODY RECOMPOSITION TRANSFORMATION SYSTEM

Target: 24-year-old Indian male, 170cm, 86kg, mesomorph body type.
Goal: Visible six-pack by September 2025.
Equipment: 2x8kg dumbbells, adjustable bench, 30kg wooden log, bicycle.

Reuses the pure-Python PDF engine from generate_pdf.py.
"""

from generate_pdf import PDFBuilder, Block, write_pdf, CONTENT_W


# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------
def H1(t): return Block("h1", t)
def H2(t): return Block("h2", t)
def H3(t): return Block("h3", t)
def P(t):  return Block("p", t)
def S(t):  return Block("small", t)
def U(t):  return Block("bullet", t)
def BR():  return Block("spacer", "8")
def PB():  return Block("pagebreak")
def RULE(): return Block("rule")
def TBL(rows, widths, header=True):
    return Block("table", rows=rows, col_widths=widths, header=header)


# ------------------------------------------------------------------
# CONTENT BUILDER
# ------------------------------------------------------------------
def build_blocks():
    B = []

    # ========== COVER ==========
    B.append(H1("BODY RECOMPOSITION TRANSFORMATION SYSTEM"))
    B.append(H2("Six-Pack by September - Complete Blueprint"))
    B.append(P(
        "Profile: 24-year-old Indian male | 170 cm | 86 kg | Mesomorph body type. "
        "Goal: Drop from 86 kg to 74-76 kg, reduce body fat from ~25% to 12-13%, "
        "achieve visible six-pack abs by September 2025. This is a 5-month "
        "structured plan covering training, nutrition, recovery, and lifestyle."))
    B.append(S(
        "Equipment available: 2x8kg dumbbells, adjustable bench, 30kg wooden log, "
        "bicycle. Budget-friendly Indian diet. Supplement budget: Rs.2000/month max."))
    B.append(RULE())


    # ========== SECTION 1: BODY RECOMPOSITION ROADMAP ==========
    B.append(H2("1. BODY RECOMPOSITION ROADMAP"))
    B.append(P(
        "The transformation is split into 5 monthly phases. Each phase has specific "
        "fat-loss targets, waist measurements, and visual milestones. Mesomorphs "
        "respond well to structured caloric deficits with high protein, so expect "
        "steady progress if adherence is above 90%."))
    B.append(BR())

    B.append(H3("Monthly Targets"))
    B.append(TBL(rows=[
        ["Month", "Weight (kg)", "Body Fat %", "Waist (inches)", "Abs Milestone"],
        ["May (Start)", "86", "~25%", "36-37", "No visible abs, soft midsection"],
        ["June (End)", "83", "~22%", "35", "Upper ab outline visible in good light"],
        ["July (End)", "80", "~19%", "33.5", "Top 2 abs visible, obliques showing"],
        ["August (End)", "77", "~15-16%", "32", "4-pack visible, serratus emerging"],
        ["September (End)", "74-76", "~12-13%", "30.5-31", "Full 6-pack, V-taper, vascularity"],
    ], widths=[75, 75, 70, 85, 178]))

    B.append(BR())
    B.append(H3("Key Principles"))
    B.append(U("Caloric deficit of 500-700 kcal/day = ~0.5-0.75 kg fat loss per week."))
    B.append(U("Protein at 1.6-2.0 g/kg bodyweight to preserve muscle during the cut."))
    B.append(U("Progressive overload on compound movements to maintain strength signals."))
    B.append(U("Refeed days every 10-14 days at maintenance calories to prevent metabolic adaptation."))
    B.append(U("Sleep 7-8 hours minimum - growth hormone peaks during deep sleep."))
    B.append(U("Waist measurement is the most reliable fat-loss indicator (not just scale weight)."))
    B.append(U("Abs become visible at 12-15% body fat for Indian males (higher subcutaneous fat genetically)."))
    B.append(U("Final month (Sep): water manipulation and sodium control for peak definition."))

    B.append(PB())


    # ========== SECTION 2: 6-DAY WORKOUT PLAN ==========
    B.append(H2("2. 6-DAY WORKOUT PLAN"))
    B.append(P(
        "Push-Pull-Legs split repeated twice per week. Each session is 90-120 minutes "
        "including warm-up and abs. Focus on V-taper (wide shoulders, narrow waist), "
        "compound movements with available equipment, and maximum calorie burn."))
    B.append(BR())

    B.append(H3("Weekly Split Overview"))
    B.append(TBL(rows=[
        ["Day", "Focus", "Duration", "Cardio"],
        ["Monday", "Push (Chest, Shoulders, Triceps)", "90 min", "10 min cycling HIIT"],
        ["Tuesday", "Pull (Back, Biceps, Rear Delts)", "90 min", "10 min cycling HIIT"],
        ["Wednesday", "Legs + Abs", "100 min", "20 min cycling steady"],
        ["Thursday", "Push (Shoulder-emphasis) + Abs", "90 min", "10 min cycling HIIT"],
        ["Friday", "Pull (Back-emphasis) + Abs", "90 min", "10 min cycling HIIT"],
        ["Saturday", "Legs + Full Abs + Cardio", "120 min", "30 min cycling"],
        ["Sunday", "Active Recovery", "30-45 min", "Light walk/stretch"],
    ], widths=[70, 200, 70, 143]))

    B.append(BR())
    B.append(H3("Day 1 - Push A (Chest + Shoulders + Triceps)"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Tempo", "Notes"],
        ["Dumbbell Floor Press", "4 x 12-15", "60s", "3-1-2", "Squeeze chest at top"],
        ["Incline DB Press (bench)", "4 x 10-12", "60s", "3-1-2", "Upper chest focus"],
        ["Log Clean & Press", "4 x 8-10", "90s", "2-1-2", "Full body compound"],
        ["DB Lateral Raises", "4 x 15-20", "45s", "2-0-2", "V-taper builder"],
        ["DB Overhead Press", "3 x 10-12", "60s", "3-1-1", "Seated on bench"],
        ["Diamond Push-ups", "3 x failure", "45s", "2-1-2", "Tricep finisher"],
        ["DB Skull Crushers", "3 x 12-15", "45s", "3-1-1", "On bench"],
        ["Push-up Burnout", "2 x failure", "60s", "fast", "Wide, narrow, regular"],
    ], widths=[130, 70, 40, 50, 193]))

    B.append(BR())
    B.append(H3("Day 2 - Pull A (Back + Biceps + Rear Delts)"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Tempo", "Notes"],
        ["Log Bent-Over Rows", "4 x 10-12", "90s", "2-1-3", "Wide grip, squeeze lats"],
        ["DB Single-Arm Rows", "4 x 10-12/arm", "60s", "2-1-3", "Full stretch at bottom"],
        ["DB Reverse Flyes", "4 x 15-20", "45s", "2-0-2", "Rear delt + upper back"],
        ["DB Bicep Curls", "4 x 12-15", "45s", "3-1-2", "Supinate at top"],
        ["DB Hammer Curls", "3 x 12-15", "45s", "3-1-2", "Brachialis focus"],
        ["Log Deadlift", "4 x 8-10", "90s", "2-1-2", "Hip hinge, flat back"],
        ["DB Shrugs", "3 x 15-20", "45s", "2-2-1", "Hold at top 2 sec"],
        ["Superman Holds", "3 x 30 sec", "30s", "hold", "Lower back endurance"],
    ], widths=[130, 80, 40, 50, 183]))


    B.append(BR())
    B.append(H3("Day 3 - Legs + Abs"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Tempo", "Notes"],
        ["DB Goblet Squats", "4 x 15-20", "60s", "3-1-2", "Deep squat, heels flat"],
        ["Log Squats (front)", "4 x 10-12", "90s", "3-1-2", "Log on shoulders"],
        ["DB Bulgarian Split Squat", "3 x 12/leg", "60s", "3-1-2", "Rear foot on bench"],
        ["DB Romanian Deadlift", "4 x 12-15", "60s", "3-1-2", "Hamstring stretch"],
        ["DB Calf Raises (on step)", "4 x 20-25", "30s", "2-2-1", "Full ROM"],
        ["Walking Lunges (DB)", "3 x 20 steps", "60s", "2-0-2", "Long stride"],
        ["Wall Sit", "3 x 45-60 sec", "30s", "hold", "Quad endurance"],
        ["Cycling HIIT", "20 min", "-", "-", "30s sprint / 30s easy"],
    ], widths=[135, 80, 40, 50, 178]))

    B.append(BR())
    B.append(H3("Day 4 - Push B (Shoulder Emphasis + Abs)"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Tempo", "Notes"],
        ["Log Overhead Press", "4 x 8-10", "90s", "2-1-2", "Primary shoulder builder"],
        ["DB Arnold Press", "4 x 10-12", "60s", "3-1-2", "Full shoulder activation"],
        ["DB Lateral Raise (drop set)", "4 x 12+8+8", "60s", "2-0-2", "Triple drop on last 2"],
        ["DB Front Raise", "3 x 12-15", "45s", "2-0-2", "Alternate arms"],
        ["Incline DB Press", "3 x 12-15", "60s", "3-1-2", "Upper chest"],
        ["Pike Push-ups", "3 x 10-15", "45s", "2-1-2", "Shoulder bodyweight"],
        ["DB Kickbacks", "3 x 15-20", "30s", "2-1-2", "Squeeze tricep"],
        ["Close-Grip Push-ups", "2 x failure", "45s", "2-1-2", "Finisher"],
    ], widths=[145, 80, 40, 50, 168]))

    B.append(BR())
    B.append(H3("Day 5 - Pull B (Back Emphasis + Abs)"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Tempo", "Notes"],
        ["Log Rows (underhand)", "4 x 10-12", "90s", "2-1-3", "Lower lat emphasis"],
        ["DB Pullover (on bench)", "4 x 12-15", "60s", "3-1-2", "Lat stretch + serratus"],
        ["DB Bent-Over Rows", "4 x 10-12", "60s", "2-1-3", "Both arms together"],
        ["Face Pulls (band/towel)", "4 x 15-20", "30s", "2-1-2", "Rear delt + posture"],
        ["DB Concentration Curls", "3 x 12/arm", "45s", "3-1-2", "Peak contraction"],
        ["DB Zottman Curls", "3 x 10-12", "45s", "3-1-2", "Forearm development"],
        ["Inverted Rows (log)", "3 x 12-15", "60s", "2-1-2", "Bodyweight back"],
        ["DB Farmer Walk", "3 x 40m", "60s", "-", "Grip + core stability"],
    ], widths=[140, 80, 40, 50, 173]))


    B.append(BR())
    B.append(H3("Day 6 - Legs B + Full Abs + Cardio"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Tempo", "Notes"],
        ["Log Squats (back)", "5 x 8-10", "90s", "3-1-2", "Max depth"],
        ["DB Sumo Squats", "4 x 15-20", "60s", "3-1-2", "Inner thigh + glutes"],
        ["DB Step-Ups (bench)", "3 x 12/leg", "60s", "2-0-2", "Drive through heel"],
        ["DB Hip Thrusts (bench)", "4 x 15-20", "60s", "2-2-1", "Glute squeeze 2 sec"],
        ["Nordic Curl Negatives", "3 x 5-8", "60s", "slow ecc", "Anchor feet under log"],
        ["Single-Leg Calf Raise", "3 x 15/leg", "30s", "2-2-1", "Balance + strength"],
        ["Cycling Steady-State", "30 min", "-", "-", "Fat-burning zone (60-70% HR)"],
    ], widths=[140, 80, 40, 55, 168]))

    B.append(BR())
    B.append(H3("Progressive Overload Strategy"))
    B.append(U("Week 1-2: Learn form, use listed reps at moderate effort (RPE 7-8)."))
    B.append(U("Week 3-4: Add 1-2 reps per set OR decrease rest by 10 seconds."))
    B.append(U("Week 5-6: Add tempo pauses (2-sec squeeze) to increase time under tension."))
    B.append(U("Week 7-8: Add drop sets on isolation moves, superset antagonist muscles."))
    B.append(U("Week 9-12: Increase log weight (add sandbags), use 1.5 rep technique."))
    B.append(U("Week 13-16: Giant sets, mechanical drop sets, pre-exhaust techniques."))
    B.append(U("Week 17-20: Peak phase - shorter rest (30-45s), higher volume, AMRAP finishers."))
    B.append(U("Every session: Log weights, reps, and RPE in a notebook. Beat last week."))

    B.append(PB())


    # ========== SECTION 3: ABS & CORE SPECIALIZATION ==========
    B.append(H2("3. ABS & CORE SPECIALIZATION"))
    B.append(P(
        "Abs are revealed through fat loss but BUILT through training. Train abs 4-5x "
        "per week with progressive overload. Focus on lower abs (hardest to reveal for "
        "Indian males) and vacuum training for a tight waistline."))
    B.append(BR())

    B.append(H3("Phase 1: Foundation (Weeks 1-6)"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Focus"],
        ["Dead Bug", "3 x 12/side", "30s", "Core stability + TVA activation"],
        ["Reverse Crunches", "3 x 15-20", "30s", "Lower abs"],
        ["Plank Hold", "3 x 45-60 sec", "30s", "Anti-extension endurance"],
        ["Bicycle Crunches", "3 x 20/side", "30s", "Obliques + rectus"],
        ["Stomach Vacuum", "5 x 20-30 sec", "15s", "Transversus abdominis"],
        ["Leg Raises (flat)", "3 x 12-15", "30s", "Lower abs"],
    ], widths=[140, 80, 40, 223]))

    B.append(BR())
    B.append(H3("Phase 2: Intermediate (Weeks 7-12)"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Focus"],
        ["Hanging Knee Raises (log bar)", "4 x 12-15", "30s", "Lower abs - advanced"],
        ["Ab Wheel Rollout (from knees)", "3 x 10-12", "45s", "Full core anti-extension"],
        ["Weighted Crunches (DB on chest)", "4 x 15-20", "30s", "Upper abs overload"],
        ["Side Plank + Hip Dip", "3 x 12/side", "30s", "Oblique strength"],
        ["Flutter Kicks", "3 x 30 sec", "20s", "Lower ab endurance"],
        ["Stomach Vacuum (standing)", "5 x 30-45 sec", "15s", "TVA - progressed"],
        ["Dragon Flag Negatives", "3 x 5-8", "60s", "Full core strength"],
    ], widths=[160, 75, 40, 208]))

    B.append(BR())
    B.append(H3("Phase 3: Advanced (Weeks 13-20)"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Reps", "Rest", "Focus"],
        ["Hanging Leg Raises (straight)", "4 x 10-12", "45s", "Lower abs peak"],
        ["Weighted Decline Crunches", "4 x 12-15", "30s", "Upper abs - DB behind head"],
        ["Pallof Press (band)", "3 x 12/side", "30s", "Anti-rotation"],
        ["V-Ups", "3 x 15-20", "30s", "Full rectus abdominis"],
        ["Stomach Vacuum (kneeling)", "5 x 45-60 sec", "15s", "Competition-level TVA"],
        ["L-Sit Hold (on DBs)", "3 x 15-25 sec", "45s", "Isometric lower abs"],
        ["Ab Circuit (no rest)", "3 rounds", "90s", "Crunch+leg raise+plank x 15 each"],
    ], widths=[160, 75, 40, 208]))

    B.append(BR())
    B.append(H3("Vacuum Training Protocol"))
    B.append(U("Morning (empty stomach): 5 sets of stomach vacuums, hold 20-60 seconds."))
    B.append(U("Week 1-4: Lying down position, 20 sec holds, 5 reps."))
    B.append(U("Week 5-8: Kneeling position (harder), 30 sec holds, 5 reps."))
    B.append(U("Week 9-12: Standing position (hardest), 45 sec holds, 5 reps."))
    B.append(U("Week 13+: During ALL exercises - keep vacuum engaged. Bracing habit."))
    B.append(U("Goal: Reduce waist by 1-2 inches from TVA strengthening alone."))

    B.append(PB())


    # ========== SECTION 4: COMPLETE DIET PLAN ==========
    B.append(H2("4. COMPLETE DIET PLAN"))
    B.append(P(
        "Calorie target: 1800-2000 kcal/day for aggressive fat loss while preserving "
        "muscle. Protein: 130-150g/day. Carbs: 150-180g (timed around workouts). "
        "Fats: 45-55g. All meals use cheap, commonly available Indian foods."))
    B.append(BR())

    B.append(H3("Macro Split"))
    B.append(TBL(rows=[
        ["Macro", "Grams/Day", "Calories", "% of Total", "Timing Priority"],
        ["Protein", "130-150g", "520-600 kcal", "30-32%", "Every meal, especially post-workout"],
        ["Carbohydrates", "150-180g", "600-720 kcal", "33-38%", "Pre/post workout, breakfast"],
        ["Fats", "45-55g", "405-495 kcal", "22-26%", "Avoid pre-workout, spread evenly"],
        ["Fiber", "25-35g", "-", "-", "Every meal for satiety"],
        ["TOTAL", "~1850-1900", "1850-1900 kcal", "100%", "Consistent daily"],
    ], widths=[80, 75, 85, 70, 173]))

    B.append(BR())
    B.append(H3("Daily Meal Plan - Option A (Non-Veg Days)"))
    B.append(TBL(rows=[
        ["Meal", "Time", "Foods", "Calories", "Protein"],
        ["Meal 1 (Breakfast)", "7:00 AM", "3 whole eggs + 2 whites scrambled, 2 brown bread, 1 banana", "450", "30g"],
        ["Meal 2 (Mid-Morning)", "10:00 AM", "Soya chunk salad (50g dry) + cucumber + lemon", "200", "25g"],
        ["Meal 3 (Lunch)", "1:00 PM", "150g chicken breast + 1 cup rice + dal (1 katori) + salad", "500", "42g"],
        ["Meal 4 (Pre-Workout)", "4:30 PM", "1 banana + 10 almonds + black coffee", "180", "5g"],
        ["Meal 5 (Post-Workout)", "7:00 PM", "Whey protein (1 scoop) + 1 cup oats with milk", "320", "35g"],
        ["Meal 6 (Dinner)", "9:00 PM", "Paneer bhurji (100g) + 2 roti + raita", "350", "25g"],
        ["TOTAL", "-", "-", "2000", "162g"],
    ], widths=[105, 55, 210, 50, 63]))

    B.append(BR())
    B.append(H3("Daily Meal Plan - Option B (Budget Veg Days)"))
    B.append(TBL(rows=[
        ["Meal", "Time", "Foods", "Calories", "Protein"],
        ["Meal 1", "7:00 AM", "Moong dal chilla (3) + mint chutney + 1 glass milk", "380", "28g"],
        ["Meal 2", "10:00 AM", "Roasted chana (50g) + 1 apple", "220", "12g"],
        ["Meal 3", "1:00 PM", "Rajma/chole (1.5 cup) + 1 cup rice + salad + curd", "520", "22g"],
        ["Meal 4", "4:30 PM", "Peanut butter toast (1 bread) + black coffee", "200", "8g"],
        ["Meal 5", "7:00 PM", "Soya chunks (50g dry) + whey (1 scoop) + banana", "380", "45g"],
        ["Meal 6", "9:00 PM", "Tofu/paneer stir-fry (150g) + 2 roti", "350", "28g"],
        ["TOTAL", "-", "-", "2050", "143g"],
    ], widths=[105, 55, 210, 50, 63]))


    B.append(BR())
    B.append(H3("High-Protein Indian Foods - Cost Comparison"))
    B.append(TBL(rows=[
        ["Food", "Serving", "Protein", "Cost (Rs.)", "Cost per 10g Protein"],
        ["Eggs (whole)", "4 eggs", "24g", "28-32", "Rs.12-13"],
        ["Soya Chunks (dry)", "50g", "26g", "8-10", "Rs.3-4 (CHEAPEST)"],
        ["Chicken Breast", "100g", "31g", "35-45", "Rs.12-15"],
        ["Paneer", "100g", "18g", "40-50", "Rs.22-28"],
        ["Moong Dal", "100g (dry)", "24g", "12-15", "Rs.5-6"],
        ["Chana/Rajma", "100g (dry)", "20-22g", "10-12", "Rs.5-6"],
        ["Peanuts (raw)", "50g", "13g", "8-10", "Rs.6-8"],
        ["Curd/Dahi", "200g", "7g", "15-20", "Rs.22-28"],
        ["Milk (toned)", "500ml", "16g", "25-30", "Rs.15-18"],
        ["Whey Protein", "1 scoop (30g)", "24g", "45-55", "Rs.19-23"],
        ["Tofu", "100g", "17g", "30-40", "Rs.18-24"],
    ], widths=[105, 75, 55, 70, 178]))

    B.append(BR())
    B.append(H3("Monthly Grocery List (Budget: Rs.5000-6000/month food)"))
    B.append(TBL(rows=[
        ["Item", "Quantity/Month", "Approx Cost (Rs.)"],
        ["Eggs", "120 (1 tray + extra)", "700-800"],
        ["Chicken Breast", "3 kg", "600-750"],
        ["Soya Chunks", "2 kg", "200-250"],
        ["Paneer", "2 kg", "600-700"],
        ["Moong/Masoor Dal", "2 kg", "250-300"],
        ["Chana/Rajma", "1.5 kg", "150-200"],
        ["Oats", "1 kg", "150-180"],
        ["Brown Bread", "8 packs", "320-400"],
        ["Milk (toned)", "15 litres", "750-900"],
        ["Rice", "3 kg", "200-250"],
        ["Atta (wheat flour)", "5 kg", "200-250"],
        ["Fruits (banana, apple)", "Weekly", "400-500"],
        ["Vegetables + salad", "Weekly", "600-800"],
        ["Peanut Butter (1kg)", "1 jar", "250-350"],
        ["Cooking Oil", "1 litre", "150-180"],
        ["Curd/Dahi", "Daily", "400-500"],
        ["TOTAL", "-", "Rs.5500-6500"],
    ], widths=[140, 120, 223]))

    B.append(BR())
    B.append(H3("Supplement Stack (Rs.2000/month Budget)"))
    B.append(TBL(rows=[
        ["Supplement", "Brand", "Monthly Cost", "Dosage", "Why"],
        ["Whey Protein (1kg)", "MuscleBlaze Raw/ON", "Rs.900-1200", "1 scoop/day", "Hit protein target easily"],
        ["Creatine Monohydrate", "MuscleBlaze/Fast&Up", "Rs.400-500", "5g/day", "Strength + muscle fullness"],
        ["Multivitamin", "HealthKart/Revital", "Rs.200-300", "1 tab/day", "Cover micronutrient gaps"],
        ["Fish Oil (Omega 3)", "HealthVit/Carbamide", "Rs.200-300", "1000mg/day", "Joint health + fat loss"],
        ["TOTAL", "-", "Rs.1700-2300", "-", "Within Rs.2000 budget"],
    ], widths=[110, 100, 80, 70, 123]))

    B.append(BR())
    B.append(H3("Supplement Comparison: Whey vs Soya Chunks"))
    B.append(U("MuscleBlaze Raw Whey (1kg, Rs.1100): 24g protein/scoop, fast absorbing, 33 servings. Best post-workout."))
    B.append(U("ON Gold Standard (1kg, Rs.2800): Premium, 24g protein, better taste. Over budget - skip unless on sale."))
    B.append(U("Soya Chunks (1kg, Rs.100-120): 52g protein per 100g dry, CHEAPEST protein source in India. Use 50-100g/day."))
    B.append(U("Verdict: Use soya chunks as primary protein filler (2-3 meals/day) + 1 scoop whey post-workout. Best of both worlds."))
    B.append(U("Note: Soya is safe at 50-100g/day for males. The estrogen myth is debunked for moderate consumption."))

    B.append(PB())


    # ========== SECTION 5: PRE/POST WORKOUT GUIDE ==========
    B.append(H2("5. PRE/POST WORKOUT NUTRITION & HYDRATION"))
    B.append(P(
        "Proper pre and post workout nutrition maximizes performance and recovery. "
        "No need for expensive supplements - homemade options work just as well."))
    B.append(BR())

    B.append(H3("Homemade Pre-Workout (30-45 min before training)"))
    B.append(TBL(rows=[
        ["Ingredient", "Amount", "Purpose"],
        ["Black Coffee (strong)", "150-200ml (2 tsp instant)", "Caffeine: energy + fat oxidation"],
        ["Raw Honey", "1 tablespoon (15g)", "Quick carbs for energy"],
        ["Pink Salt / Table Salt", "1/4 teaspoon", "Sodium for pumps + hydration"],
        ["Warm Water", "200ml", "Hydration base"],
        ["Optional: Lemon juice", "Half lemon", "Vitamin C + alkalinity"],
    ], widths=[130, 140, 213]))

    B.append(BR())
    B.append(P("Mix coffee + honey + salt in warm water. Drink 30 min before workout. This gives you:"))
    B.append(U("~150mg caffeine (equivalent to commercial pre-workout)"))
    B.append(U("Quick-release energy from honey (12g carbs)"))
    B.append(U("Better muscle pumps from sodium (improves blood flow)"))
    B.append(U("Total cost: Rs.5-8 per serving vs Rs.50-80 for commercial pre-workout"))

    B.append(BR())
    B.append(H3("Pre-Workout Meal (60-90 min before training)"))
    B.append(U("Option A: 1 banana + 10 almonds + black coffee (180 kcal, 5g protein)"))
    B.append(U("Option B: 2 brown bread + 1 tbsp peanut butter + coffee (250 kcal, 10g protein)"))
    B.append(U("Option C: 1 cup oats with water + 5 dates + coffee (280 kcal, 8g protein)"))
    B.append(U("Key: Moderate carbs + low fat + caffeine. Avoid heavy meals that cause sluggishness."))

    B.append(BR())
    B.append(H3("Post-Workout Nutrition (within 30-60 min after training)"))
    B.append(TBL(rows=[
        ["Timing", "What to Eat", "Purpose"],
        ["Immediately (0-15 min)", "Whey protein shake + 1 banana", "Fast protein + glycogen spike"],
        ["30-60 min later", "Full meal: rice/roti + chicken/paneer + dal", "Sustained recovery"],
        ["If no whey available", "3 egg whites + 2 whole eggs + 2 bread", "Whole food alternative"],
        ["Budget option", "Soya chunk curry (50g dry) + 1 cup rice", "Cheapest high-protein recovery"],
    ], widths=[120, 200, 163]))

    B.append(BR())
    B.append(H3("Hydration Protocol"))
    B.append(TBL(rows=[
        ["Time", "Amount", "What"],
        ["Waking up", "500ml", "Plain water with lemon + pinch salt"],
        ["Pre-workout", "300-400ml", "Pre-workout drink (coffee+honey+salt)"],
        ["During workout", "500-700ml", "Water with pinch of salt (sip every 10 min)"],
        ["Post-workout", "500ml", "Water + protein shake"],
        ["Throughout day", "2-2.5 litres", "Plain water / green tea / buttermilk"],
        ["Before bed", "200ml", "Small amount (avoid sleep disruption)"],
        ["DAILY TOTAL", "4-4.5 litres", "Minimum in Indian summer heat"],
    ], widths=[100, 80, 303]))

    B.append(BR())
    B.append(U("Signs of dehydration: dark yellow urine, headache, low energy, poor pumps."))
    B.append(U("Add electrolytes on heavy training days: ORS packet (Rs.5) or nimbu pani with salt."))
    B.append(U("Avoid: Cold drinks, packaged juices (hidden sugar), excessive tea/coffee (>3 cups)."))

    B.append(PB())


    # ========== SECTION 6: GUT HEALTH ==========
    B.append(H2("6. GUT HEALTH & DIGESTION"))
    B.append(P(
        "A bloated gut hides abs even at low body fat. Indian males commonly have "
        "bloating issues due to high-fiber diets, spices, and dairy sensitivity. "
        "Fixing gut health can visually reveal abs 2-3 weeks faster."))
    B.append(BR())

    B.append(H3("Daily Gut Health Protocol"))
    B.append(TBL(rows=[
        ["Time", "Action", "Benefit"],
        ["Morning (empty stomach)", "Warm water + lemon + 1 tsp apple cider vinegar", "Stimulates digestion, reduces bloating"],
        ["With breakfast", "1 cup homemade curd/dahi (probiotic)", "Natural probiotic - L. acidophilus"],
        ["Mid-morning", "Ajwain water (1 tsp seeds in warm water)", "Reduces gas and indigestion"],
        ["Lunch", "Include raw salad (cucumber, carrot, radish)", "Digestive enzymes + fiber"],
        ["Evening", "1 glass chaas/buttermilk with jeera + hing", "Probiotic + digestive spices"],
        ["Before dinner", "Saunf (fennel) tea or just chew 1 tsp saunf", "Prevents post-dinner bloating"],
        ["Before bed", "Isabgol husk (1 tsp) in warm water if needed", "Soluble fiber, regular bowels"],
    ], widths=[110, 180, 193]))

    B.append(BR())
    B.append(H3("Probiotic-Rich Indian Foods"))
    B.append(U("Homemade curd (dahi) - 200g daily: Best natural probiotic, cheap and effective."))
    B.append(U("Buttermilk (chaas) with roasted jeera: Cooling, probiotic, aids protein digestion."))
    B.append(U("Idli/dosa batter (fermented): Naturally fermented, easy to digest, good for gut."))
    B.append(U("Kanji (fermented carrot water): Traditional probiotic drink from North India."))
    B.append(U("Pickles (achaar) in small amounts: Fermented versions provide good bacteria."))
    B.append(U("Kombucha (if available): Modern option, Rs.100-150/bottle, use occasionally."))

    B.append(BR())
    B.append(H3("Bloating Reduction - What to Avoid"))
    B.append(U("Reduce: Carbonated drinks, chewing gum, eating too fast, talking while eating."))
    B.append(U("Limit: Raw onion, excess garlic, cabbage/cauliflower at night (gas-forming)."))
    B.append(U("Avoid: Packaged/processed foods, MSG, artificial sweeteners (sorbitol, sucralose)."))
    B.append(U("Fix: If dairy causes bloating, switch to lactose-free milk or curd (curd has less lactose)."))
    B.append(U("Tip: Soak all dal/legumes overnight before cooking - reduces flatulence significantly."))
    B.append(U("Tip: Add hing (asafoetida) + jeera to all dal preparations - traditional anti-gas remedy."))

    B.append(BR())
    B.append(H3("Fiber Intake Strategy"))
    B.append(U("Target 25-35g fiber daily from: oats, dal, vegetables, fruits, isabgol."))
    B.append(U("Increase fiber GRADUALLY (5g/week) to avoid initial bloating."))
    B.append(U("Always drink extra water when increasing fiber (fiber absorbs water)."))
    B.append(U("Best sources: Oats (4g/cup), moong dal (15g/cup cooked), apple (4g), guava (5g)."))

    B.append(PB())


    # ========== SECTION 7: SKIN & HAIR ==========
    B.append(H2("7. SKIN & HAIR HEALTH"))
    B.append(P(
        "A lean physique looks 10x better with clear skin and healthy hair. "
        "Aggressive dieting can damage both if micronutrients are neglected. "
        "Focus on zinc, biotin, vitamin C, omega-3, and hydration."))
    B.append(BR())

    B.append(H3("Foods for Clear Skin"))
    B.append(TBL(rows=[
        ["Nutrient", "Food Sources", "Benefit", "Daily Target"],
        ["Vitamin C", "Amla (1-2), orange, lemon, guava", "Collagen synthesis, glow", "75-90mg"],
        ["Zinc", "Pumpkin seeds (1 tbsp), eggs, chicken", "Acne prevention, healing", "11mg"],
        ["Omega-3", "Fish oil, walnuts (5-6), flaxseeds (1 tbsp)", "Anti-inflammatory, reduces acne", "1-2g"],
        ["Vitamin E", "Almonds (10), sunflower seeds, peanuts", "Antioxidant, skin repair", "15mg"],
        ["Vitamin A", "Carrot, sweet potato, spinach, papaya", "Skin cell turnover", "900mcg"],
        ["Water", "4+ litres daily", "Hydration, toxin flush, plump skin", "4-4.5L"],
        ["Probiotics", "Curd, chaas, fermented foods", "Gut-skin axis, reduces acne", "Daily"],
    ], widths=[70, 165, 135, 113]))

    B.append(BR())
    B.append(H3("Foods for Hair Health"))
    B.append(TBL(rows=[
        ["Nutrient", "Food Sources", "Benefit"],
        ["Biotin (B7)", "Eggs (2-3/day), almonds, sweet potato", "Hair growth + strength"],
        ["Iron", "Spinach, jaggery, pomegranate, dates", "Prevents hair fall from anemia"],
        ["Protein", "Already 130-150g/day - sufficient", "Hair is 95% keratin (protein)"],
        ["Zinc", "Pumpkin seeds, chickpeas, meat", "Prevents hair thinning"],
        ["Vitamin D", "20 min morning sunlight + eggs", "Follicle cycling"],
        ["Omega-3", "Walnuts, flaxseeds, fish oil supplement", "Scalp health, reduces dryness"],
    ], widths=[80, 200, 203]))

    B.append(BR())
    B.append(H3("Skin & Hair Routine"))
    B.append(U("Morning: 10-15 min direct sunlight (vitamin D) + drink amla juice or eat 1 amla."))
    B.append(U("Post-workout: Wash face with cold water to close pores. Don't touch face with gym hands."))
    B.append(U("Night: Apply aloe vera gel or coconut oil on face. Simple, no expensive products needed."))
    B.append(U("Hair: Oil massage 2x/week (coconut or castor oil), leave overnight, wash with mild shampoo."))
    B.append(U("Sleep: 7-8 hours is the #1 skin repair mechanism. Poor sleep = dark circles + dull skin."))
    B.append(U("Avoid: Excess sugar (causes glycation = aging), fried foods, smoking, alcohol."))
    B.append(U("Budget tip: Multivitamin (Rs.200/month) covers most micronutrient gaps during a cut."))

    B.append(PB())


    # ========== SECTION 8: POSTURE & APT CORRECTION ==========
    B.append(H2("8. POSTURE & ANTERIOR PELVIC TILT CORRECTION"))
    B.append(P(
        "Anterior Pelvic Tilt (APT) makes your belly look bigger than it is by "
        "pushing the lower abdomen forward. Common in desk workers and Indians who "
        "sit cross-legged. Fixing APT can visually flatten your stomach by 1-2 inches "
        "WITHOUT losing any fat."))
    B.append(BR())

    B.append(H3("Understanding APT"))
    B.append(U("Tight muscles: Hip flexors (psoas, rectus femoris) + lower back (erector spinae)."))
    B.append(U("Weak muscles: Glutes (gluteus maximus) + abdominals (especially lower abs)."))
    B.append(U("Fix: Stretch the tight ones, strengthen the weak ones. 10-15 min daily."))
    B.append(U("Self-test: Stand with back against wall. If you can fit more than a flat hand between lower back and wall, you likely have APT."))

    B.append(BR())
    B.append(H3("Daily APT Correction Routine (15 min)"))
    B.append(TBL(rows=[
        ["Exercise", "Sets x Duration", "Target", "Notes"],
        ["Kneeling Hip Flexor Stretch", "3 x 45 sec/side", "Psoas release", "Squeeze glute of back leg"],
        ["Couch Stretch", "2 x 60 sec/side", "Rectus femoris", "Rear foot elevated on bench"],
        ["Glute Bridges", "3 x 15-20", "Glute activation", "Squeeze at top for 2 sec"],
        ["Dead Bug", "3 x 10/side", "Core stability", "Keep lower back pressed to floor"],
        ["Cat-Cow Stretch", "2 x 10 reps", "Spinal mobility", "Slow, controlled movement"],
        ["Posterior Pelvic Tilt (standing)", "3 x 10", "Awareness drill", "Tuck pelvis under, flatten back"],
        ["Plank with Posterior Tilt", "3 x 30-45 sec", "Core + posture", "Actively tuck pelvis during plank"],
        ["Pigeon Stretch", "2 x 45 sec/side", "Hip external rotators", "Deep hip opener"],
    ], widths=[140, 85, 105, 153]))

    B.append(BR())
    B.append(H3("Additional Posture Fixes"))
    B.append(U("Upper Cross Syndrome: If you have rounded shoulders + forward head, add chin tucks (3x15) and wall angels (3x10)."))
    B.append(U("Desk posture: Set phone alarm every 45 min to stand, stretch hip flexors for 30 sec."))
    B.append(U("Sleep position: Avoid sleeping on stomach (worsens APT). Sleep on back with pillow under knees."))
    B.append(U("During workouts: Consciously engage glutes and brace core on EVERY exercise."))
    B.append(U("Timeline: Noticeable improvement in 3-4 weeks with daily practice. Full correction in 8-12 weeks."))
    B.append(U("Why it matters for abs: Fixed posture = flatter lower belly = abs visible 2-3% higher body fat."))

    B.append(PB())


    # ========== SECTION 9: DAILY RULES & DISCIPLINE ==========
    B.append(H2("9. DAILY RULES & DISCIPLINE"))
    B.append(P(
        "Consistency beats intensity. These non-negotiable rules ensure you stay on "
        "track for 5 months. Print this page and stick it on your wall."))
    B.append(BR())

    B.append(H3("Daily Non-Negotiable Checklist"))
    B.append(TBL(rows=[
        ["#", "Rule", "Why"],
        ["1", "Train 6 days/week - NO EXCUSES (even 30 min counts)", "Habit > motivation"],
        ["2", "Hit 130g+ protein every single day", "Muscle preservation during cut"],
        ["3", "Drink 4+ litres water", "Fat metabolism + skin + performance"],
        ["4", "Sleep 7-8 hours (10:30 PM - 5:30 AM)", "Recovery + hormone optimization"],
        ["5", "Morning stomach vacuum (5 sets) + posture check", "Tight waist + APT correction"],
        ["6", "Track calories (at least estimate) - MyFitnessPal or notebook", "What gets measured gets managed"],
        ["7", "10,000+ steps daily (cycling counts)", "NEAT calorie burn"],
        ["8", "No sugar, no fried food, no processed junk on regular days", "Empty calories destroy deficit"],
        ["9", "Take progress photo every Sunday morning (same light)", "Visual tracking > scale"],
        ["10", "5 min gratitude/visualization before bed", "Mental game is 50% of transformation"],
    ], widths=[20, 280, 183]))

    B.append(BR())
    B.append(H3("Cheat Meal Rules"))
    B.append(U("Frequency: 1 cheat meal every 10-14 days (NOT a cheat day). Earned, not entitled."))
    B.append(U("Timing: Always after your hardest training day (leg day). Glycogen refill."))
    B.append(U("Limit: Stay within 2500-3000 kcal total for that day (not unlimited)."))
    B.append(U("Choose wisely: Biryani, butter chicken with naan, pizza - pick ONE, enjoy it fully."))
    B.append(U("No guilt: It's strategic. Refeed prevents metabolic adaptation and leptin crash."))
    B.append(U("Next day: Back to plan immediately. No 'I already ruined it' mentality."))
    B.append(U("Alcohol: Avoid completely during the 5 months. Even 2 beers = 400 empty calories + poor recovery + 2-3 days of water retention."))

    B.append(BR())
    B.append(H3("Sleep Optimization Rules"))
    B.append(U("Fixed schedule: Sleep at 10:30 PM, wake at 5:30 AM (7 hours). Same on weekends."))
    B.append(U("No screens 30 min before bed (blue light blocks melatonin)."))
    B.append(U("Room: Dark (use curtains), cool (AC at 24-25C or fan), quiet."))
    B.append(U("No caffeine after 3:00 PM (coffee has 6-hour half-life)."))
    B.append(U("Last meal 2-3 hours before bed (avoid heavy dinner causing acid reflux)."))
    B.append(U("If you can't sleep: 5 min deep breathing (4-7-8 technique) or magnesium supplement."))

    B.append(BR())
    B.append(H3("What to Absolutely Avoid"))
    B.append(U("Sugar: Soft drinks, packaged juice, mithai, biscuits, ketchup (hidden sugar)."))
    B.append(U("Fried food: Samosa, pakora, chips, French fries - high calorie, zero nutrition."))
    B.append(U("Alcohol: Beer belly is real. Alcohol stops fat oxidation for 24-48 hours."))
    B.append(U("White bread/maida: Naan, white bread, biscuits - spike insulin, promote fat storage."))
    B.append(U("Late-night eating: No food after 9:30 PM. Metabolism slows at night."))
    B.append(U("Overthinking/comparing: Don't compare with enhanced (steroid) physiques on Instagram."))
    B.append(U("Skipping meals: Leads to binge eating later. Eat every 3-4 hours."))

    B.append(PB())


    # ========== SECTION 10: PROGRESS TRACKING ==========
    B.append(H2("10. PROGRESS TRACKING SYSTEM"))
    B.append(P(
        "What gets measured gets managed. Track these metrics weekly to ensure "
        "you're on track for the September deadline. Adjust calories/cardio based "
        "on data, not feelings."))
    B.append(BR())

    B.append(H3("Weekly Measurement Protocol"))
    B.append(TBL(rows=[
        ["Metric", "When to Measure", "How", "Target Trend"],
        ["Body Weight", "Daily morning (fasted), avg weekly", "Same scale, after bathroom, before water", "0.5-0.75 kg/week loss"],
        ["Waist Circumference", "Every Sunday morning", "At navel level, relaxed, exhale normally", "0.5-1 cm/week decrease"],
        ["Chest", "Every 2 weeks", "At nipple level, relaxed", "Maintain or slight decrease"],
        ["Shoulders", "Every 2 weeks", "Widest point, arms at sides", "Maintain (V-taper goal)"],
        ["Arms (flexed)", "Every 2 weeks", "Peak of bicep, flexed", "Maintain size while leaning"],
        ["Body Fat % (estimate)", "Monthly", "Navy method: neck + waist circumference", "2-3% drop per month"],
    ], widths=[90, 120, 160, 113]))

    B.append(BR())
    B.append(H3("Progress Photo Protocol"))
    B.append(U("Frequency: Every Sunday morning, fasted, after bathroom."))
    B.append(U("Poses: Front relaxed, front flexed (abs), side relaxed, side flexed, back double bicep."))
    B.append(U("Lighting: Same spot, same light source (natural window light is best)."))
    B.append(U("Clothing: Same shorts/underwear every time for consistency."))
    B.append(U("Storage: Create a folder on phone - 'Transformation 2025'. Compare monthly, not daily."))
    B.append(U("Tip: Photos show progress that the mirror and scale miss. Trust the photos."))

    B.append(BR())
    B.append(H3("Weekly Review Template (Every Sunday)"))
    B.append(TBL(rows=[
        ["Question", "This Week's Answer"],
        ["Average weight this week?", "___ kg (write actual)"],
        ["Waist measurement?", "___ inches"],
        ["Training sessions completed (out of 6)?", "___/6"],
        ["Average daily protein (estimate)?", "___g"],
        ["Average daily calories?", "___ kcal"],
        ["Sleep average (hours)?", "___ hrs"],
        ["Water intake consistent (4L+)?", "Yes / No"],
        ["Energy levels (1-10)?", "___"],
        ["What went well?", "(write 1-2 things)"],
        ["What needs improvement?", "(write 1-2 things)"],
        ["Adjustments for next week?", "(increase cardio/reduce carbs/etc)"],
    ], widths=[250, 233]))

    B.append(BR())
    B.append(H3("When to Adjust the Plan"))
    B.append(U("If weight stalls for 2+ weeks: Reduce carbs by 20-30g/day OR add 10 min cardio per session."))
    B.append(U("If energy crashes: Add a refeed day (eat at maintenance, extra 300-400 carbs)."))
    B.append(U("If strength drops significantly: Reduce deficit slightly (add 100-150 kcal from protein)."))
    B.append(U("If waist not shrinking but weight dropping: You're likely gaining muscle - GREAT sign."))
    B.append(U("If bloated consistently: Review gut health section, check dairy/fiber tolerance."))
    B.append(U("If sleep suffers: Reduce evening training intensity, add magnesium, check caffeine timing."))

    B.append(BR())
    B.append(H3("Month-End Assessment"))
    B.append(TBL(rows=[
        ["Month", "Check", "Action if Behind"],
        ["May End", "Lost 2-3 kg? Waist down 1-1.5 inch?", "Increase cardio to 20 min daily"],
        ["June End", "At 83 kg? Waist 35? Upper abs showing?", "Reduce carbs by 20g, add HIIT session"],
        ["July End", "At 80 kg? Waist 33.5? 2 abs visible?", "Add fasted morning cardio 3x/week"],
        ["August End", "At 77 kg? Waist 32? 4-pack visible?", "Final push: drop to 1700 kcal, max cardio"],
        ["September", "74-76 kg? Waist 31? Full 6-pack?", "Peak week: water/sodium manipulation"],
    ], widths=[70, 200, 213]))

    B.append(BR())
    B.append(RULE())
    B.append(H2("FINAL NOTE"))
    B.append(P(
        "This transformation is 100% achievable in 5 months for a mesomorph with "
        "discipline. The math is simple: 500-700 kcal deficit x 150 days = 10-12 kg "
        "fat loss. Combined with 130g+ protein and progressive training, you'll "
        "preserve muscle and reveal the six-pack underneath. Trust the process, "
        "track the data, and show up every single day. See you in September with abs."))
    B.append(S("Prepared: May 2025. Review and adjust monthly based on progress data."))

    return B



# ------------------------------------------------------------------
# MAIN
# ------------------------------------------------------------------
def main():
    blocks = build_blocks()
    builder = PDFBuilder()
    builder.render(blocks)
    builder.add_footers("Body Recomposition Transformation System")

    output_path = "Body_Recomposition_Transformation_System.pdf"
    write_pdf(output_path, builder, "BODY RECOMPOSITION TRANSFORMATION SYSTEM")
    print(f"PDF generated: {output_path}")
    print(f"Total pages: {len(builder.pages)}")


if __name__ == "__main__":
    main()
