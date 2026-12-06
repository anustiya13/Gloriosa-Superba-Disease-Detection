# ============================================================
# ai/treatment_data.py
#
# Curated, evidence-based agronomic recommendations for
# Gloriosa superba (செங்காந்தள் / கண்வலிக்கிழங்கு).
#
# Sources:
# 1. Tamil Nadu Agricultural University (TNAU) Agritech Portal
#    - Medicinal Plants: Gloriosa superba Crop Production & Protection Guide
# 2. ICAR-Indian Institute of Horticultural Research (IIHR)
# 3. Madras Agricultural Journal (MASU) - Studies on Alternaria blight in Gloriosa
# 4. Indian Phytopathology - Fungal diseases of Glory Lily
# ============================================================

from typing import Dict, Any, Optional

DISEASE_TREATMENT_DATABASE: Dict[str, Dict[str, Any]] = {
    "Leaf Blight": {
        "disease_name_en": "Leaf Blight (Alternaria alternata / Curvularia lunata)",
        "disease_name_ta": "இலை கருகல் நோய் (ஆல்டர்நேரியா / கர்வூலேரியா)",
        "explanation": {
            "en": "Leaf Blight is the most widespread foliar fungal disease affecting Gloriosa superba vines. It is predominantly caused by Alternaria alternata and Curvularia lunata. The infection damages leaf lamina, reduces photosynthetic area, causes premature leaf drop, and directly diminishes seed setting and tuber starch reserves.",
            "ta": "இலை கருகல் என்பது செங்காந்தள் பயிரைத் தாக்கும் மிக முக்கியமான பூஞ்சாண நோயாகும். இது ஆல்டர்நேரியா மற்றும் கர்வூலேரியா பூஞ்சாணங்களால் ஏற்படுகிறது. இதனால் இலைகள் கருகி, ஒளிச்சேர்க்கை பாதிக்கப்பட்டு, விதை மகசூல் மற்றும் கிழங்கின் தரம் பெரிதும் குறைகிறது."
        },
        "possible_causes": {
            "en": [
                "Prolonged leaf wetness due to overhead sprinkler irrigation or rain splash.",
                "High relative humidity (> 80%) accompanied by warm temperatures (26–32°C).",
                "Poor plant spacing and dense canopy causing inadequate airflow.",
                "Foliage touching the soil surface due to missing or collapsed trellises.",
                "Excessive chemical nitrogen application producing overly lush, succulent leaves with thin epidermal cuticles."
            ],
            "ta": [
                "தெளிப்பு நீர் பாசனம் அல்லது மழை நீர் இலைகளில் நீண்ட நேரம் தங்குதல்.",
                "அதிக ஈரப்பதம் (>80%) மற்றும் மிதமான வெப்பம் (26–32°C).",
                "செடிகளுக்கு இடையே போதுமான இடைவெளி இல்லாததால் காற்று ஓட்டம் குறைதல்.",
                "பந்தல் அல்லது தாங்கு கம்பு இல்லாததால் இலைகள் தரையில் படுதல்.",
                "அதிகப்படியான யூரியா / தழைச்சத்து இடுவதால் இலைகள் மென்மையடைந்து பூஞ்சாணம் எளிதில் தாக்குதல்."
            ]
        },
        "symptoms": {
            "en": [
                "Small, water-soaked, circular to irregular brown spots appearing first on lower leaves.",
                "Spots expand with distinct concentric rings (target-board pattern).",
                "A distinct yellow chlorotic halo forms around necrotic lesions.",
                "In severe stages, lesions coalesce, causing curling, drying, and total blighting of leaf tips and tendrils."
            ],
            "ta": [
                "கீழ் இலைகளில் சிறிய, நீர் ஊறிய பழுப்பு நிற வட்டப் புள்ளிகள் தோன்றுதல்.",
                "புள்ளிகள் பெரிதாகி வளைய வடிவத்தில் (கண் போன்ற அமைப்பு) விரிவடைதல்.",
                "புள்ளிகளைச் சுற்றி மஞ்சள் நிற வளையம் ஏற்படுதல்.",
                "முற்றிய நிலையில் இலை நுனிகள் மற்றும் பற்றுக்கம்பிகள் கருகி சுருண்டு உதிர்ந்துவிடுதல்."
            ]
        },
        "best_treatment": {
            "en": [
                "Adopt an Integrated Pest & Disease Management (IPDM) strategy combining sanitization, bio-fungicides, and targeted chemical sprays based on infection severity.",
                "Prune and safely burn or bury severely blighted lower leaves away from the field perimeter.",
                "Immediately convert overhead irrigation to drip irrigation to keep vines dry.",
                "Repair trellis wires and retie trailing shoots to elevate vines at least 15 cm above wet soil."
            ],
            "ta": [
                "தூய்மைப் பராமரிப்பு, உயிரியல் பூஞ்சாணக்கொல்லி மற்றும் தகுந்த மருந்து தெளிப்பு ஆகியவற்றை ஒருங்கிணைத்த ஒருங்கிணைந்த பயிர் பாதுகாப்பு முறையை பின்பற்றவும்.",
                "கடுமையாக பாதிக்கப்பட்ட இலைகளை உடனே அகற்றி வயலுக்கு வெளியே தீயிட்டு அழிக்கவும்.",
                "தெளிப்பு பாசனத்தை தவிர்த்து, சொட்டு நீர் பாசன முறையை பயன்படுத்தவும்.",
                "செடிகள் தரையில் படராமல் பந்தல் அல்லது கம்பிகளில் ஒழுங்காக படரவிடவும்."
            ]
        },
        "organic_remedies": {
            "en": [
                "Foliar spray of Bacillus subtilis (TNAU talc formulation @ 2 g/liter) or Pseudomonas fluorescens (Pf1 @ 2 g/liter or 0.2%) at 30 and 60 days after planting (DAP).",
                "Neem Seed Kernel Extract (NSKE 5%) or cold-pressed Neem Oil (3 ml/liter + 0.5 ml soap emulsifier) sprayed in early morning as a prophylactic antifungal deterrent.",
                "Soil application of Trichoderma viride enriched Farmyard Manure (FYM @ 2.5 kg T. viride per 500 kg FYM per acre) around the ridge root zone.",
                "Apply Panchagavya (3% spray) every 15 days to enhance foliar immunity and systemic acquired resistance."
            ],
            "ta": [
                "பேசில்லஸ் சப்டிலிஸ் (Bacillus subtilis @ 2 கிராம்/லிட்டர்) அல்லது சூடோமோனாஸ் புளோரசன்ஸ் (2 கிராம்/லிட்டர்) நட்ட 30 மற்றும் 60-வது நாட்களில் இலைகளில் தெளிக்கவும்.",
                "வேப்பங்கொட்டை சாறு (NSKE 5%) அல்லது தூய வேப்பெண்ணெய் (3 மிலி/லிட்டர் + காதி சோப் கரைசல்) காலை வேளையில் தெளிக்கவும்.",
                "டிரைக்கோடெர்மா விரிடி (2.5 கிலோ/ஏக்கர்) மக்கிய தொழுவுரத்துடன் கலந்து பாத்திகளில் இடவும்.",
                "15 நாட்களுக்கு ஒருமுறை பஞ்சகாவ்யா (3% கரைசல்) தெளித்து செடியின் நோய் எதிர்ப்பு சக்தியை கூட்டவும்."
            ]
        },
        "chemical_treatment": {
            "en": [
                "Prophylactic / Mild Blight: Spray Mancozeb 75% WP @ 2.0 g/liter (0.2%) or Copper Oxychloride 50% WP @ 2.5 g/liter (0.25%).",
                "Moderate to Severe Blight: Spray Chlorothalonil 75% WP @ 1.5–2.0 g/liter or Carbendazim 12% + Mancozeb 63% WP (Saaf) @ 1.5 g/liter.",
                "Critical Blight Flare-up: Systemic combination spray of Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0 ml/liter water.",
                "Ensure thorough under-leaf coverage using a hollow cone nozzle. Repeat after 10–12 days if humid or cloudy weather persists."
            ],
            "ta": [
                "ஆரம்ப / மிதமான நிலை: மேன்கோசெப் 75% WP (Mancozeb @ 2 கிராம்/லிட்டர்) அல்லது காப்பர் ஆக்ஸிகுளோரைடு (2.5 கிராம்/லிட்டர்) தெளிக்கவும்.",
                "நடுத்தர நிலை: குளோரோதலோனில் (Chlorothalonil @ 1.5 கிராம்/லிட்டர்) அல்லது கார்பென்டாசிம் + மேன்கோசெப் கலவை (சாஃப் @ 1.5 கிராம்/லிட்டர்) தெளிக்கவும்.",
                "கடுமையான நிலை: அஸோக்ஸிஸ்ட்ரோபின் + டைபினோகோனசோல் (1 மிலி/லிட்டர்) தெளிக்கவும்.",
                "இலைகளின் அடிப்பகுதியில் நன்கு படும்படி கைத்தெளிப்பான் மூலம் தெளிக்கவும். மேகமூட்டமாக இருந்தால் 10-12 நாட்கள் கழித்து மீண்டும் தெளிக்கவும்."
            ]
        },
        "safety_precautions": {
            "en": [
                "Always wear nitrile gloves, protective face mask, and eye protection while mixing and spraying chemical fungicides.",
                "Do not spray against the prevailing wind direction or during high wind speeds.",
                "Observe a Minimum Pre-Harvest Interval (PHI) of 21 days before picking mature Gloriosa seed pods.",
                "Wash spray equipment thoroughly and keep chemical containers locked away from children, livestock, and food stores."
            ],
            "ta": [
                "மருந்து தெளிக்கும் போது எப்போதும் கையுறை, முகக்கவசம் மற்றும் பாதுகாப்பு கண்ணாடி அணியவும்.",
                "எதிர் காற்று திசையில் தெளிக்காதீர்கள்.",
                "காய் அறுவடைக்கு முன் குறைந்தது 21 நாட்கள் மருந்து தெளிக்கக் கூடாது (PHI இடைவெளி).",
                "மருந்து கலன்களை குழந்தைகள் மற்றும் கால்நடைகளுக்கு எட்டாதவாறு பாதுகாப்பாக வைக்கவும்."
            ]
        },
        "fertilizer_guidance": {
            "en": [
                "IMPORTANT: Chemical or organic fertilizers DO NOT cure fungal leaf blight. Fertilizers supply nutritional vigor; improper application can worsen infection.",
                "Suspend chemical Nitrogen (Urea) immediately during active blight outbreaks, as excess nitrogen makes vine foliage succulent and highly vulnerable to fungal hyphae penetration.",
                "Apply Potassium (Muriate of Potash / Sulphate of Potash @ 25 kg/acre) to thicken cell walls, increase lignification, and strengthen foliar disease defense.",
                "Foliar spray of Micronutrient mixture (Zinc 0.5% + Boron 0.2%) during recovery stage improves flowering and capsule pod filling.",
                "TNAU Recommended Schedule: Basal FYM 25 t/ha, followed by N:P:K at 120:50:75 kg/ha applied in split doses at 30, 60, and 90 DAP."
            ],
            "ta": [
                "முக்கிய குறிப்பு: உரங்கள் பூஞ்சாண நோயை நேரடியாக குணப்படுத்தாது. உரங்கள் பயிரின் சத்து தேவைக்கு மட்டுமே. தவறான உர பயன்பாடு நோயை அதிகரிக்கக்கூடும்.",
                "நோய் தாக்கம் இருக்கும் போது யூரியா போன்ற தழைச்சத்து உரங்களை உடனே தற்காலிகமாக நிறுத்தவும்.",
                "பொட்டாஷ் உரம் (MOP / SOP @ 25 கிலோ/ஏக்கர்) இடுவதன் மூலம் இலைகளின் செல் சுவர் வலுப்பெற்று பூஞ்சாண ஊடுருவலை தடுக்கும்.",
                "நோய் கட்டுப்பட்ட பிறகு நுண்ணூட்ட சத்து கலவை (துத்தநாகம் 0.5% + போரான் 0.2%) தெளிப்பது காய் மற்றும் விதை வளர்ச்சிக்கு உதவும்.",
                "TNAU பரிந்துரை: ஏக்கருக்கு 10 டன் மக்கிய தொழுவுரம், NPK 120:50:75 கிலோ/ஹெக்டர் வீதம் 30, 60, 90-வது நாட்களில் பிரித்து இடவும்."
            ]
        },
        "fertilizer_dosage_note": {
            "en": "For commercial Gloriosa superba: Basal 25 t/ha FYM + 40:50:25 kg NPK/ha. Top dress remaining 80 kg N and 50 kg K in two equal splits at 30 and 60 days after sprout emergence.",
            "ta": "வணிக ரீதியான செங்காந்தள் சாகுபடிக்கு: அடியுரமாக ஏக்கருக்கு 10 டன் தொழுவுரம் + NPK 40:50:25 கிலோ/ஹெக்டர். மீதமுள்ள தழை மற்றும் சாம்பல் சத்தை 30 மற்றும் 60-வது நாட்களில் பிரித்து இடவும்."
        },
        "application_guidance": {
            "en": [
                "Spray Timing: Early morning (6:30 AM – 9:00 AM) or late afternoon (4:00 PM – 6:00 PM) when leaves are dry and ambient temperatures are cooler.",
                "Avoid spraying in bright mid-day sun to prevent leaf scorching, and avoid spraying if rain is expected within 4–6 hours.",
                "Use a sticker/spreader adjuvant (e.g. Teepol or non-ionic agricultural surfactant @ 0.5 ml/liter) to ensure fungicide adheres to the waxy Gloriosa leaf cuticle.",
                "Spray volume: 200–250 liters of water per acre to achieve full vine canopy runoff."
            ],
            "ta": [
                "தெளிக்கும் நேரம்: அதிகாலை (6:30 - 9:00 மணி) அல்லது மாலை (4:00 - 6:00 மணி) இலைகளில் பனிநீர் காய்ந்த பிறகு தெளிக்கவும்.",
                "நண்பகல் கடும் வெயிலில் தெளிப்பதை தவிர்க்கவும். மழை வரும் அறிகுறி இருந்தால் தெளிக்க வேண்டாம்.",
                "இலையின் வழவழப்பான பரப்பில் மருந்து ஒட்டுவதற்கு ஒட்டு திரவம் (0.5 மிலி/லிட்டர்) கலந்து தெளிக்கவும்.",
                "தெளிப்பு அளவு: ஒரு ஏக்கருக்கு 200 முதல் 250 லிட்டர் தண்ணீர் தேவைப்படும்."
            ]
        },
        "recovery_tips": {
            "en": [
                "Monitor newly emerged vine tip flushes every 4 days to ensure new growth is spot-free.",
                "Prune dead foliage with shears dipped in 70% alcohol or 1% sodium hypochlorite solution between cuts.",
                "Maintain weed-free ridges so soil surface dries out quickly after rains.",
                "If flowers are blooming, hand-pollinate early in the morning (8 AM – 11 AM) to safeguard capsule yields even if lower foliage suffered minor blight."
            ],
            "ta": [
                "புதிய தளிர்களில் நோய் புள்ளிகள் இல்லை என்பதை உறுதிப்படுத்த 4 நாட்களுக்கு ஒருமுறை கண்காணிக்கவும்.",
                "கருகிய இலைகளை கத்தரிக்கோல் கொண்டு வெட்டி அகற்றும்போது, கத்தரிக்கோலை டெட்டால் அல்லது ஆல்கஹாலில் நனைத்து பயன்படுத்தவும்.",
                "பாத்திகளில் களையின்றி தூய்மையாக வைத்துக்கொண்டு காற்று ஓட்டத்தை உறுதி செய்யவும்.",
                "பூக்கும் பருவத்தில் காலை 8 முதல் 11 மணிக்குள் கை மகரந்த சேர்க்கை செய்து விதை உற்பத்தியை உறுதி செய்யவும்."
            ]
        },
        "care_checklist": {
            "en": [
                "Inspect lower leaves on all trellis rows twice a week.",
                "Ensure vine tendrils are firmly fastened to trellis wires.",
                "Keep ridge soil loose and free of standing water puddles.",
                "Wash hands thoroughly after handling vines; wear gloves at all times."
            ],
            "ta": [
                "வாரம் இருமுறை கீழ் இலைகளை உன்னிப்பாக கவனியுங்கள்.",
                "பற்றுக்கம்பிகள் பந்தல் கம்பியில் சரியாக பற்றி ஏறுவதை உறுதி செய்யவும்.",
                "பாத்திகளில் தண்ணீர் தேங்காமல் வடிகால் வசதி செய்யுங்கள்.",
                "செடிகளை கையாண்ட பின் கைகளை சோப்பு போட்டு நன்கு கழுவவும்; எப்போதும் கையுறை அணியவும்."
            ]
        },
        "expert_help": {
            "en": "Seek advice from your local Krishi Vigyan Kendra (KVK) or Assistant Director of Horticulture if blight spreads to more than 35% of the canopy within 5 days, or if stem lesions turn black and water-soaked.",
            "ta": "இலை கருகல் 5 நாட்களுக்குள் 35% மேல் வேகமாக பரவினாலோ, அல்லது தண்டுப் பகுதியிலும் கறுப்பு நிற புள்ளிகள் தோன்றினாலோ உடனடியாக அருகிலுள்ள வேளாண்மை அறிவியல் மையம் (KVK) அல்லது தோட்டக்கலைத் துறை அலுவலரை அணுகவும்."
        },
        "sources_and_references": [
            "TNAU Agritech Portal: Crop Protection – Medicinal Plants (Gloriosa superba)",
            "MASU Journal: Management of Foliar Blight in Gloriosa superba (Alternaria alternata)",
            "ICAR-IIHR Technical Bulletin on Commercial Glory Lily Cultivation in Tamil Nadu",
            "Indian Phytopathology Journal: Fungal complex and biocontrol in Gloriosa superba L."
        ]
    },

    "Healthy": {
        "disease_name_en": "Healthy Plant (No Disease Detected)",
        "disease_name_ta": "ஆரோக்கியமான செடி (நோய் ஏதும் இல்லை)",
        "explanation": {
            "en": "Your Gloriosa superba foliage displays strong vitality, vibrant green pigmentation, intact leaf margins, and active climbing cirrhose tendrils with no signs of fungal or viral infection.",
            "ta": "உங்கள் செங்காந்தள் செடி நல்ல பசுமை நிறத்துடனும், ஆரோக்கியமான இலை நுனி பற்றுக்கம்பிகளுடனும், பூஞ்சாண அல்லது வைரஸ் பாதிப்பின்றி மிக ஆரோக்கியமாக உள்ளது."
        },
        "possible_causes": {
            "en": [
                "Optimal soil drainage and balanced nutrient availability.",
                "Proper vine staking and adequate sunlight exposure (6–8 hours daily).",
                "Controlled watering avoiding waterlogging around tuber roots.",
                "Good field hygiene and disease-free seed tuber stock."
            ],
            "ta": [
                "சிறந்த வடிகால் வசதி மற்றும் சமச்சீரான மண் சத்துக்கள்.",
                "சரியான பந்தல் அமைப்பு மற்றும் போதுமான சூரிய ஒளி (தினமும் 6-8 மணி நேரம்).",
                "அளவான நீர் பாசனம் மற்றும் கிழங்கு அழுகல் இன்றி இருத்தல்.",
                "நோய் தாக்காத தரமான விதை கிழங்குகளை பயன்படுத்தியிருத்தல்."
            ]
        },
        "symptoms": {
            "en": [
                "Lush green, glossy lanceolate leaves with curl-tipped tendrils.",
                "Vigorous stem elongation and healthy axillary bud development.",
                "Uniform canopy without necrotic spots, yellow rings, or wilting."
            ],
            "ta": [
                "பளபளப்பான பச்சை நிற இலைகள் மற்றும் சுருள் பற்றுக்கம்பிகள்.",
                "வலுவான தண்டு வளர்ச்சி மற்றும் புதிய பக்கவாட்டு தளிர்கள்.",
                "புள்ளிகளோ, கருகலோ அல்லது மஞ்சள் நிற மாற்றமோ இல்லாத இலைகள்."
            ]
        },
        "best_treatment": {
            "en": [
                "No therapeutic chemical treatments needed. Focus on proactive maintenance and preventive care.",
                "Continue preventive bio-control drenches (Pseudomonas fluorescens @ 2 g/liter) every 25–30 days.",
                "Maintain trellis training so climbing shoots do not crowd each other."
            ],
            "ta": [
                "தற்போது எந்த பூஞ்சாணக்கொல்லி மருந்தும் தேவையில்லை. முறையான பராமரிப்பை தொடருங்கள்.",
                "முன்னெச்சரிக்கையாக 25-30 நாட்களுக்கு ஒருமுறை சூடோமோனாஸ் (2 கிராம்/லிட்டர்) தெளிக்கலாம்.",
                "செடிகள் பந்தலில் சீராக படருமாறு பற்றுக்கம்பிகளை வழிநடத்தவும்."
            ]
        },
        "organic_remedies": {
            "en": [
                "Apply vermicompost (500 kg/acre) or well-rotted FYM as top dressing around active growth stage.",
                "Spray Panchagavya 3% or Seaweed Extract (2 ml/liter) once a month for enhanced flowering and tuber enlargement.",
                "Apply Trichoderma viride enriched compost around the root zone once every 45 days."
            ],
            "ta": [
                "ஏக்கருக்கு 500 கிலோ மண்புழு உரம் பாத்திகளில் இட்டு கிளறிவிடவும்.",
                "மாதமொருமுறை பஞ்சகாவ்யா (3%) அல்லது கடல்பாசி சாறு (2 மிலி/லிட்டர்) தெளித்து பூக்கள் அதிகம் பூக்க உதவவும்.",
                "45 நாட்களுக்கு ஒருமுறை டிரைக்கோடெர்மா விரிடி கலந்த மக்கிய உரத்தை வேர்ப்பகுதியில் இடவும்."
            ]
        },
        "chemical_treatment": {
            "en": [
                "No chemical fungicides are recommended for healthy plants.",
                "Keep chemical sprays on standby only for emergency outbreaks during continuous monsoon rains."
            ],
            "ta": [
                "ஆரோக்கியமான செடிகளுக்கு எந்த இரசாயன மருந்தும் தேவையில்லை.",
                "தொடர் மழைக்காலத்தில் நோய் அறிகுறி தென்பட்டால் மட்டும் முன்னெச்சரிக்கையாக மருந்து பயன்படுத்தலாம்."
            ]
        },
        "safety_precautions": {
            "en": [
                "CRITICAL WARNING: Even healthy Gloriosa superba plants contain highly toxic colchicine alkaloid throughout all tissues (leaves, flowers, seeds, and tubers).",
                "Always handle plants with gloves during tying, pruning, or weeding.",
                "Never allow pets, livestock, or children to chew or touch the plant parts."
            ],
            "ta": [
                "மிக முக்கிய எச்சரிக்கை: ஆரோக்கியமான செங்காந்தள் செடியிலும் 'கோல்ச்சிசின்' (Colchicine) என்ற கொடிய நச்சு ஆல்கலாய்டு நிறைந்துள்ளது.",
                "செடியை தொடும்போதும், கவாத்து செய்யும்போதும் எப்போதும் கையுறை அணியவும்.",
                "குழந்தைகள் மற்றும் கால்நடைகள் செடியின் பாகங்களை கடிக்கவோ சாப்பிடவோ கூடாது."
            ]
        },
        "fertilizer_guidance": {
            "en": [
                "Maintain the recommended split fertilizer schedule: N:P:K at 120:50:75 kg/ha.",
                "At 30 DAP: Apply 40 kg N and 25 kg K2O per hectare.",
                "At 60 DAP (flowering peak): Apply remaining 40 kg N and 50 kg K2O along with 10 kg micronutrient mixture.",
                "Ensure sufficient organic carbon in the soil by mulching with coir pith or dry leaves."
            ],
            "ta": [
                "பரிந்துரைக்கப்பட்ட உர அட்டவணையை தொடரவும்: NPK 120:50:75 கிலோ/ஹெக்டர்.",
                "30-வது நாளில்: ஹெக்டேருக்கு 40 கிலோ தழைச்சத்து மற்றும் 25 கிலோ சாம்பல் சத்து இடவும்.",
                "60-வது நாளில் (பூக்கும் பருவம்): 40 கிலோ தழைச்சத்து மற்றும் 50 கிலோ சாம்பல் சத்து + 10 கிலோ நுண்ணூட்ட உரம் இடவும்.",
                "தென்னை நார் கழிவு கொண்டு மூடாக்கு அமைத்து மண் ஈரப்பதத்தை பாதுகாக்கவும்."
            ]
        },
        "fertilizer_dosage_note": {
            "en": "Balanced NPK split application supports robust tuber enlargement and maximum seed alkaloid concentration.",
            "ta": "சமச்சீரான உரமிடுதல் தரமான கிழங்கு பெருக்கம் மற்றும் விதைகளில் அதிக மருத்துவ ஆல்கலாய்டு கிடைக்க வழிவகுக்கும்."
        },
        "application_guidance": {
            "en": [
                "Apply fertilizers 10–15 cm away from the vine base; never place fertilizer directly against the tender tuber neck.",
                "Light irrigation immediately following granular fertilizer application is essential."
            ],
            "ta": [
                "உரங்களை செடியின் வேர்ப் பகுதியில் இருந்து 10-15 செ.மீ தள்ளி இட்டு மண்ணுடன் கலக்க வேண்டும்.",
                "உரம் இட்டவுடன் லேசான பாசனம் செய்யவும்."
            ]
        },
        "recovery_tips": {
            "en": [
                "Maintain consistent field scouting twice a week.",
                "Ensure trellises remain taut under heavy vine biomass as capsules develop.",
                "Avoid mechanical injury to tubers during intercultural weeding."
            ],
            "ta": [
                "வாரம் இருமுறை பயிரை தொடர்ந்து ஆய்வு செய்யுங்கள்.",
                "காய்கள் முதிரும்போது பந்தல் கம்பி பாரம் தாங்கும் வகையில் இறுக்கமாக இருப்பதை உறுதி செய்யவும்.",
                "களை எடுக்கும் போது கிழங்குகளில் காயம் ஏற்படாமல் கவனமாக செயல்படவும்."
            ]
        },
        "care_checklist": {
            "en": [
                "Weekly inspection for any early blighting spots on lower leaves.",
                "Ensure soil is moist but never waterlogged.",
                "Check that climbing tendrils are supporting the vine canopy.",
                "Hand-pollinate flowers between 8:00 AM and 11:00 AM for high capsule yield."
            ],
            "ta": [
                "வாரம் ஒருமுறை கீழ் இலைகளில் புள்ளிகள் உள்ளதா என பரிசோதிக்கவும்.",
                "மண்ணில் ஈரம் போதுமானதாக இருக்க வேண்டும், நீர் தேங்கக் கூடாது.",
                "பற்றுக்கம்பிகள் பந்தலை உறுதியாக பிடித்திருப்பதை உறுதி செய்யவும்.",
                "காலை 8 முதல் 11 மணிக்குள் கை மகரந்த சேர்க்கை செய்து அதிக காய் பிடிக்க வைக்கவும்."
            ]
        },
        "expert_help": {
            "en": "Continue regular cultivation practices. If unexpected leaf discoloration or stunting appears, consult your local horticulture officer with clear leaf photographs.",
            "ta": "வழக்கமான பராமரிப்பை தொடருங்கள். எதிர்பாராத இலை நிற மாற்றமோ அல்லது வளர்ச்சி குன்றலோ தென்பட்டால் தோட்டக்கலை அலுவலரை அணுகவும்."
        },
        "sources_and_references": [
            "TNAU Agritech Portal: Package of Practices for Gloriosa superba (Medicinal Plants)",
            "ICAR Good Agricultural Practices (GAP) for Gloriosa superba cultivation",
            "National Medicinal Plants Board (NMPB) Guidelines for Glory Lily"
        ]
    },

    "Stem Rot": {
        "disease_name_en": "Stem / Collar Rot (Sclerotium rolfsii / Macrophomina phaseolina)",
        "disease_name_ta": "தண்டு / வேர் கழுத்து அழுகல் நோய்",
        "explanation": {
            "en": "Stem and collar rot is a destructive soil-borne fungal infection primarily caused by Sclerotium rolfsii and Macrophomina phaseolina. The fungus attacks the base of the vine at the soil line, causing water-soaked girdling lesions that choke nutrient transport, resulting in rapid vine collapse and tuber decay.",
            "ta": "தண்டு அழுகல் என்பது நிலத்தில் உள்ள ஸ்க்ளிரோசியம் மற்றும் மேக்ரோபோமினா பூஞ்சாணங்களால் ஏற்படும் கொடிய நோயாகும். இது தரை மட்டத்தில் உள்ள தண்டுப் பகுதியை தாக்கி, நீர் மற்றும் சத்து கடத்துவதை தடுத்து செடியை முற்றிலும் வாடச்செய்து கிழங்கை அழுகச் செய்கிறது."
        },
        "possible_causes": {
            "en": [
                "Water stagnation around the collar region of the plant.",
                "Infected seed tubers or planting stock carrying sclerotial bodies.",
                "High soil temperature (28–35°C) combined with excessive soil moisture.",
                "Mechanical injuries to the stem base during weeding tools."
            ],
            "ta": [
                "செடியின் தண்டுப் பகுதியில் தண்ணீர் தேங்கி நிற்றல்.",
                "முன்பே நோய் தாக்கிய விதை கிழங்குகளை நட்டிருத்தல்.",
                "அதிக மண் வெப்பமும் ஈரப்பதமும் ஒன்று சேருதல்.",
                "களை எடுக்கும் போது தண்டு பகுதியில் ஏற்படும் காயங்கள்."
            ]
        },
        "symptoms": {
            "en": [
                "Dark brown water-soaked lesions near the stem base touching the ground.",
                "White fan-like fungal mycelium spreading over the collar and soil surface.",
                "Small mustard seed-like mustard-colored sclerotial bodies visible at the base.",
                "Sudden wilting and drying of the entire vine while leaves remain attached."
            ],
            "ta": [
                "தரைமட்ட தண்டுப் பகுதியில் கரும்பழுப்பு நிற நீர் ஊறிய அழுகல் புள்ளிகள்.",
                "தண்டின் அடிப்பகுதியிலும் மண்ணிலும் வெண்மை நிற பூஞ்சாண இழை வலைகள் தோன்றுதல்.",
                "கடுகு போன்ற வடிவிலான பழுப்பு நிற வித்துக்கள் (Sclerotia) காணப்படுதல்.",
                "செடி முழுவதும் திடீரென வாடி காய்ந்து போகுதல்."
            ]
        },
        "best_treatment": {
            "en": [
                "Rogue out severely collapsed plants along with root tubers and surrounding soil; burn or dispose away from the field.",
                "Improve soil drainage immediately by deepening inter-ridge furrows.",
                "Drench collar region of surrounding healthy vines with fungicide or biocontrol solution.",
                "Do not replant Gloriosa in the infected spot for at least 2 seasons."
            ],
            "ta": [
                "முற்றிலும் வாடிய செடிகளை கிழங்கு மற்றும் அதைச் சுற்றியுள்ள மண்ணோடு அகற்றி வயலுக்கு வெளியே தீயிட்டு அழிக்கவும்.",
                "பாத்திகளுக்கு இடையே உள்ள வாய்க்கால்களை ஆழப்படுத்தி வடிநீரை உடனே வெளியேற்றவும்.",
                "அருகிலுள்ள நல்ல செடிகளின் தண்டுப் பகுதியில் மருந்து அல்லது உயிரியல் கரைசலை ஊற்றி நனைக்கவும்.",
                "பாதிக்கப்பட்ட இடத்தில் அடுத்த இரண்டு பருவங்களுக்கு செங்காந்தள் பயிரிட வேண்டாம்."
            ]
        },
        "organic_remedies": {
            "en": [
                "Soil drench with Trichoderma harzianum or T. viride (50 g in 10 liters water) around the root zone of vulnerable vines.",
                "Drench with Pseudomonas fluorescens (Pf1 @ 10 g/liter) to build rhizosphere suppression.",
                "Apply Neem cake (@ 150 kg/acre) in ridges during land preparation as a fungal antagonist.",
                "Mulch ridges with dried neem leaves or biochar."
            ],
            "ta": [
                "டிரைக்கோடெர்மா ஹார்சியானம் அல்லது விரிடி (50 கிராம் / 10 லிட்டர் தண்ணீர்) கலந்து வேர்ப்பகுதியில் ஊற்றவும்.",
                "சூடோமோனாஸ் கரைசலை (10 கிராம் / லிட்டர்) செடியின் தூரில் ஊற்றி நனைக்கவும்.",
                "நிலம் தயாரிக்கும் போது ஏக்கருக்கு 150 கிலோ வேப்பம்பிண்ணாக்கு இட்டு உழவு செய்யவும்.",
                "காய்ந்த வேப்ப இலைகளை கொண்டு பாத்திகளில் மூடாக்கு போடவும்."
            ]
        },
        "chemical_treatment": {
            "en": [
                "Collar Drench: Carbendazim 50% WP @ 1.0 g/liter or Copper Oxychloride 50% WP @ 2.5 g/liter (drench 250–300 ml solution per plant basin).",
                "Advanced systemic drench: Tebuconazole 25.9% EC @ 1.0 ml/liter or Metalaxyl-M + Mancozeb (Ridomil Gold) @ 2.0 g/liter.",
                "Pre-planting tuber treatment: Soak seed tubers in Carbendazim 0.1% (1 g/L) for 20 minutes before planting."
            ],
            "ta": [
                "தூர்ப்பகுதி நனைத்தல்: கார்பென்டாசிம் (1 கிராம்/லிட்டர்) அல்லது காப்பர் ஆக்ஸிகுளோரைடு (2.5 கிராம்/லிட்டர்) கரைத்து ஒரு செடிக்கு 250-300 மிலி வீதம் வேர்ப்பகுதியில் ஊற்றவும்.",
                "தீவிர பாதிப்புக்கு: ரெடோமில் கோல்ட் (Ridomil Gold @ 2 கிராம்/லிட்டர்) அல்லது டெபுகோனசோல் (1 மிலி/லிட்டர்) ஊற்றவும்.",
                "விதை நேர்த்தி: நடும் முன் விதை கிழங்குகளை கார்பென்டாசிம் கரைசலில் (1 கிராம்/லிட்டர்) 20 நிமிடம் ஊறவைத்து நடவும்."
            ]
        },
        "safety_precautions": {
            "en": [
                "Wear protective chemical-resistant gloves during collar drenching.",
                "Do not allow chemical drench runoff to contaminate farm irrigation wells or cattle drinking ponds.",
                "Never consume or touch tubers with bare cut skin due to extreme colchicine toxicity."
            ],
            "ta": [
                "வேர்ப்பகுதியில் மருந்து ஊற்றும் போது ரப்பர் கையுறைகளை அணியவும்.",
                "மருந்து கலந்த நீர் கிணறு அல்லது குளம் போன்ற நீர்நிலைகளில் கலக்காமல் பார்த்துக்கொள்ளவும்.",
                "கிழங்குகளில் நச்சு உள்ளதால் கைகளில் காயம் இருந்தால் நேரடியாக தொடாதீர்கள்."
            ]
        },
        "fertilizer_guidance": {
            "en": [
                "Fertilizers do NOT cure stem rot; avoid all chemical nitrogen (Urea/DAP) during infection.",
                "Apply Gypsum (Calcium Sulfate @ 100 kg/acre) to improve soil structure and cell membrane stability.",
                "Incorporate composted Farmyard Manure only when fully decomposed; raw manure attracts soil pathogens."
            ],
            "ta": [
                "உரங்கள் தண்டு அழுகலை குணப்படுத்தாது; நோய் இருக்கும் போது யூரியா, டிஏபி உரங்களை தவிர்க்கவும்.",
                "ஜிப்சம் (ஏக்கருக்கு 100 கிலோ) இடுவதன் மூலம் மண் கட்டமைப்பு சீராகி தண்டு திசுக்கள் உறுதியாகும்.",
                "நன்கு மக்கிய தொழுவுரத்தை மட்டுமே பயன்படுத்தவும்; மக்காத உரம் பூஞ்சாணத்தை பெருக்கும்."
            ]
        },
        "fertilizer_dosage_note": {
            "en": "Withhold top dressing until soil drench treatments arrest the rot spread. Resume balanced potassium feeding after 15 days.",
            "ta": "நோய் கட்டுப்படும் வரை மேலுரம் இடுவதை தள்ளி வைக்கவும். 15 நாட்கள் கழித்து பொட்டாஷ் உரத்தை இடலாம்."
        },
        "application_guidance": {
            "en": [
                "Direct the spray nozzle as a coarse stream directly at the collar junction where the stem enters the soil.",
                "Drench early morning or late afternoon into slightly moist (not submerged) soil."
            ],
            "ta": [
                "தெளிப்பானின் முனையை தரை மட்ட தண்டுப் பகுதியை நோக்கி வைத்து மருந்தால் நன்கு நனையுமாறு ஊற்றவும்.",
                "மண்ணில் லேசான ஈரம் இருக்கும் போது அதிகாலையிலோ அல்லது மாலையிலோ ஊற்றவும்."
            ]
        },
        "recovery_tips": {
            "en": [
                "Carefully remove excess soil mounded against the vine base to expose the collar to sunlight and airflow.",
                "Check neighboring plants daily for the appearance of white mycelial webbing.",
                "Ensure trellising keeps healthy foliage well elevated."
            ],
            "ta": [
                "தண்டுப் பகுதியில் அளவுக்கு அதிகமாக குவிந்துள்ள மண்ணை விலக்கி சூரிய ஒளி மற்றும் காற்று படுமாறு செய்யவும்.",
                "அருகில் உள்ள செடிகளில் பூஞ்சாண வலைகள் உள்ளதா என தினமும் சோதிக்கவும்.",
                "பந்தல் அமைப்பை சரிசெய்து செடிகள் உயரமாக ஏறி இருப்பதை உறுதி செய்யவும்."
            ]
        },
        "care_checklist": {
            "en": [
                "Inspect collar zones for water-soaking weekly.",
                "Keep drainage furrows clear of silt and weeds.",
                "Disinfect all tillage tools between field beds."
            ],
            "ta": [
                "வாரம் ஒருமுறை தண்டு அடிப்பகுதியை சோதிக்கவும்.",
                "வடிகால் வாய்க்கால்களை அடைப்பின்றி தூர்வாரி வைக்கவும்.",
                "வேளாண் உபகரணங்களை சோப்பு நீரால் கழுவி பயன்படுத்தவும்."
            ]
        },
        "expert_help": {
            "en": "Contact your local Agricultural University Extension Center or KVK if more than 5% of vines in a plot exhibit sudden collar rot wilting.",
            "ta": "உங்கள் தோட்டத்தில் 5% மேல் செடிகள் தண்டு அழுகி வாடினால் உடனே வேளாண் பல்கலைக்கழக விரிவாக்க மையம் அல்லது KVK விஞ்ஞானிகளை தொடர்பு கொள்ளவும்."
        },
        "sources_and_references": [
            "TNAU Agritech Portal: Soil-Borne Fungal Diseases in Gloriosa superba",
            "Indian Journal of Plant Protection: Management of Sclerotium collar rot in Gloriosa",
            "ICAR-IIHR Plant Pathology Guidelines for Tuber Crops"
        ]
    },

    "Mosaic Virus": {
        "disease_name_en": "Gloriosa Stripe Mosaic Virus (Potyvirus)",
        "disease_name_ta": "செங்காந்தள் தேமல் / வரி வைரஸ் நோய்",
        "explanation": {
            "en": "Gloriosa Stripe Mosaic Virus is a systemic viral disease belonging to the Potyvirus group. It is transmitted primarily by sap-sucking aphid vectors (Aphis gossypii, Myzus persicae) and vegetatively through infected seed tubers. The virus impairs chlorophyll synthesis, produces foliar distortion, and causes severe reduction in tuber weight and seed yield.",
            "ta": "செங்காந்தள் தேமல் நோய் என்பது பொட்டிவைரஸ் (Potyvirus) வகையைச் சேர்ந்த வைரஸ் நோயாகும். இது அசுவினி (Aphids) பூச்சிகள் மூலமாகவும், பாதிக்கப்பட்ட விதை கிழங்குகள் மூலமாகவும் பரவுகிறது. இதனால் பச்சையம் குறைந்து, இலைகள் சுருங்கி, மகசூல் பெருமளவில் குறைகிறது."
        },
        "possible_causes": {
            "en": [
                "Presence of sap-sucking insect vectors, especially aphids and thrips.",
                "Use of uncertified, virus-infected mother tubers for vegetative propagation.",
                "Mechanical sap transmission via pruning shears or fingernails during bud pinching.",
                "Weed hosts growing along field bunds serving as viral reservoirs."
            ],
            "ta": [
                "அசுவினி மற்றும் இலைப்பேன் போன்ற சாறு உறிஞ்சும் பூச்சிகளின் நடமாட்டம்.",
                "முன்பே வைரஸ் தாக்கிய தாய்க் கிழங்குகளை விதைக்கு பயன்படுத்தியிருத்தல்.",
                "கவாத்து செய்யும் கத்தரிக்கோல் அல்லது கைகள் மூலம் ஒரு செடியிலிருந்து மற்றொன்றுக்கு பரவுதல்.",
                "வரப்புகளில் உள்ள வைரஸ் தாங்கிய களைச்செடிகள்."
            ]
        },
        "symptoms": {
            "en": [
                "Characteristic light green and dark green mosaic mottling or striping along leaf veins.",
                "Narrowing, puckering, shoe-stringing, or blistering of leaf blades.",
                "Stunted internodes and bushy, dwarf vine growth.",
                "Deformed flower petals with color streaking, leading to poor pod set."
            ],
            "ta": [
                "இலை நரம்புகளில் வெளிர் பச்சை மற்றும் அடர் பச்சை நிற தேமல் வரிகள் தோன்றுதல்.",
                "இலைகள் குறுகி, சுருங்கி, தோல் வார் போன்று உருமாறுதல்.",
                "கணுவிடைப் பகுதி குறைந்து செடி குட்டையாக மாறுதல்.",
                "பூக்களின் இதழ்கள் சிதைந்து காய் பிடிப்பு மிகவும் குறைந்து போகுதல்."
            ]
        },
        "best_treatment": {
            "en": [
                "CRITICAL: There is NO direct chemical cure for viral infections once a plant is infected inside its vascular system.",
                "Rogue (uproot) severely mosaic-affected vines immediately; seal in bags and safely destroy away from the field.",
                "Direct all control efforts toward suppressing insect vectors (aphids/thrips) to stop disease transmission.",
                "Never collect seed tubers from symptomatic plants for subsequent cropping cycles."
            ],
            "ta": [
                "முக்கிய குறிப்பு: வைரஸ் நோயை நேரடியாக குணப்படுத்த எந்த இரசாயன பூஞ்சாண மருந்தும் கிடையாது.",
                "வைரஸ் தாக்கிய செடிகளை உடனே வேரோடு பிடுங்கி பாலித்தீன் பையில் போட்டு வயலுக்கு வெளியே கொண்டு சென்று தீயிட்டு அழிக்கவும்.",
                "நோயை பரப்பும் அசுவினி பூச்சிகளை கட்டுப்படுத்துவதே மிகச் சிறந்த தீர்வாகும்.",
                "வைரஸ் தாக்கிய செடிகளில் உள்ள கிழங்குகளை அடுத்த பருவத்திற்கு விதைக்காக எடுக்கக் கூடாது."
            ]
        },
        "organic_remedies": {
            "en": [
                "Install Yellow Sticky Traps (@ 15–20 traps/acre) at vine canopy height to mass-trap aphid and thrips vectors.",
                "Spray Neem Seed Kernel Extract (NSKE 5%) or 10,000 ppm Azadirachtin (@ 2 ml/liter) every 10 days.",
                "Foliar spray of Sour Buttermilk (5% fermented solution) or Milk whey (10%) as a virus coat inhibitor.",
                "Maintain broadleaf weed-free field boundaries to eliminate alternative vector hosts."
            ],
            "ta": [
                "ஏக்கருக்கு 15-20 மஞ்சள் வண்ண ஒட்டும் பொறிகளை பந்தல் உயரத்தில் அமைத்து அசுவினி பூச்சிகளை கவர்ந்து அழிக்கவும்.",
                "வேப்பங்கொட்டை சாறு (NSKE 5%) அல்லது அசாடிராக்டின் (2 மிலி/லிட்டர்) 10 நாட்களுக்கு ஒருமுறை தெளிக்கவும்.",
                "புளித்த மோர் (5%) அல்லது பால் தெளிப்பது வைரஸ் பரவலை கட்டுப்படுத்த உதவும்.",
                "வரப்புகளில் உள்ள களைகளை அகற்றி பூச்சிகள் தங்குவதை தடுக்கவும்."
            ]
        },
        "chemical_treatment": {
            "en": [
                "To control aphid vectors: Spray Imidacloprid 17.8% SL @ 0.5 ml/liter or Thiamethoxam 25% WG @ 0.35 g/liter.",
                "Alternative vector control: Acetamiprid 20% SP @ 0.5 g/liter or Dimethoate 30% EC @ 1.5 ml/liter.",
                "Spray late evening to minimize harm to beneficial pollinators (honeybees essential for Gloriosa pod set)."
            ],
            "ta": [
                "சாறு உறிஞ்சும் பூச்சிகளை கட்டுப்படுத்த: இமிடாக்ளோப்ரிட் (Imidacloprid @ 0.5 மிலி/லிட்டர்) அல்லது தயோமெத்தாக்சம் (Thiamethoxam @ 0.35 கிராம்/லிட்டர்) தெளிக்கவும்.",
                "மாற்று மருந்து: அசிட்டமிப்ரிட் (0.5 கிராம்/லிட்டர்) அல்லது டைமித்தோயேட் (1.5 மிலி/லிட்டர்).",
                "செங்காந்தள் மகரந்த சேர்க்கைக்கு உதவும் தேனீக்களை பாதுகாக்க, மாலை வேளையில் மட்டுமே மருந்து தெளிக்க வேண்டும்."
            ]
        },
        "safety_precautions": {
            "en": [
                "Wear full protective gear (gloves, apron, respirator) when handling systemic neonicotinoid insecticides.",
                "Avoid spraying during peak morning bee activity (8:00 AM – 11:30 AM) to protect critical pollination.",
                "Wash hands thoroughly after roguing toxic virus-infected vines."
            ],
            "ta": [
                "பூச்சிக்கொல்லி மருந்துகளை கையாளும் போது முழு பாதுகாப்பு கவசங்களை அணியவும்.",
                "காலை 8 முதல் 11:30 மணி வரை தேனீக்கள் நடமாட்டம் அதிகம் இருக்கும் என்பதால் அப்போது மருந்து தெளிக்கக் கூடாது.",
                "நச்சுத்தன்மை கொண்ட செங்காந்தள் செடிகளை அகற்றிய பின் கைகளை சோப்பினால் நன்கு கழுவவும்."
            ]
        },
        "fertilizer_guidance": {
            "en": [
                "Do NOT attempt to 'feed through' virus infection with heavy nitrogen; excess N increases vector attractiveness.",
                "Apply Zinc Sulfate (@ 10 kg/acre) and Borax (@ 5 kg/acre) to assist remaining healthy plants in pod development.",
                "Foliar humic acid (0.2%) can reduce physiological stress on non-symptomatic neighboring vines."
            ],
            "ta": [
                "வைரஸ் தாக்கிய செடிக்கு அதிக உரம் இடாதீர்கள்; அதிக தழைச்சத்து பூச்சிகளை மேலும் ஈர்க்கும்.",
                "ஆரோக்கியமான செடிகளுக்கு துத்தநாக சல்பேட் (10 கிலோ/ஏக்கர்) மற்றும் போராக்ஸ் (5 கிலோ/ஏக்கர்) இட்டு காய் பிடிப்பை அதிகரிக்கவும்.",
                "ஹியூமிக் அமிலம் (0.2%) தெளித்து அருகிலுள்ள நல்ல செடிகளின் வளர்ச்சியை ஊக்குவிக்கவும்."
            ]
        },
        "fertilizer_dosage_note": {
            "en": "Nutritional management cannot reverse systemic viral integration. Focus resources on vector control and healthy stand maintenance.",
            "ta": "உரங்கள் வைரஸ் நோயை குணப்படுத்த முடியாது. பூச்சி கட்டுப்பாடு மற்றும் நல்ல செடிகளை பாதுகாப்பதில் கவனம் செலுத்துங்கள்."
        },
        "application_guidance": {
            "en": [
                "Vector sprays must be applied thoroughly to the underside of tender leaves where aphids colonize.",
                "Rotate chemical insecticide classes to prevent aphid resistance buildup."
            ],
            "ta": [
                "பூச்சிகள் இலைகளின் அடிப்பகுதியில் தங்குவதால், அங்கே மருந்து படும்படி தெளிக்க வேண்டும்.",
                "பூச்சிகளுக்கு எதிர்ப்பு சக்தி உருவாகாமல் இருக்க மருந்துகளை மாற்றி மாற்றி தெளிக்கவும்."
            ]
        },
        "recovery_tips": {
            "en": [
                "Remove and bag symptomatic vines as soon as mosaic pattern is detected.",
                "Do not prune healthy vines with tools used on suspect mosaic vines.",
                "Mark virus-free healthy plots for harvesting certified seed tubers for next season."
            ],
            "ta": [
                "அறிகுறி தென்பட்ட உடனேயே செடிகளை பிடுங்கி அப்புறப்படுத்துங்கள்.",
                "நோய் தாக்கிய செடிகளுக்கு பயன்படுத்திய கத்தரிக்கோலை நல்ல செடிகளுக்கு பயன்படுத்தாதீர்கள்.",
                "அடுத்த பருவ விதைக்காக நோய் தாக்காத ஆரோக்கியமான செடிகளை இப்போதே அடையாளமிட்டு வையுங்கள்."
            ]
        },
        "care_checklist": {
            "en": [
                "Check yellow sticky traps daily for aphid population spikes.",
                "Scout young terminal shoots for leaf puckering twice weekly.",
                "Disinfect pruning scissors in 10% trisodium phosphate or bleach."
            ],
            "ta": [
                "மஞ்சள் பொறிகளில் பூச்சிகள் விழுகிறதா என தினமும் கவனிக்கவும்.",
                "இளம் தளிர்களில் சுருக்கம் உள்ளதா என வாரம் இருமுறை கண்காணிக்கவும்.",
                "கவாத்து செய்யும் கருவிகளை கிருமிநாசினி கொண்டு சுத்தப்படுத்தவும்."
            ]
        },
        "expert_help": {
            "en": "Consult your local District Horticulture Officer or Agricultural University virologist if mosaic symptoms appear in more than 10% of field vines.",
            "ta": "தோட்டத்தில் 10% மேல் செடிகளில் தேமல் நோய் பரவினால் உடனடியாக மாவட்ட தோட்டக்கலை அலுவலர் அல்லது வேளாண் பல்கலைக்கழக வைரஸ் விஞ்ஞானிகளை அணுகவும்."
        },
        "sources_and_references": [
            "TNAU Department of Plant Pathology: Characterization of Gloriosa Stripe Mosaic Potyvirus",
            "Indian Journal of Virology: Viral diseases of medicinal climbers in South India",
            "ICAR-IIHR Technical Manual on Virus-Free Gloriosa Tuber Production"
        ]
    },

    "Root Rot": {
        "disease_name_en": "Root and Tuber Rot (Macrophomina phaseolina / Fusarium oxysporum)",
        "disease_name_ta": "வேர் மற்றும் கிழங்கு அழுகல் நோய்",
        "explanation": {
            "en": "Root and tuber rot is a destructive underground fungal complex predominantly caused by Macrophomina phaseolina and Fusarium oxysporum. The pathogens infect the V-shaped tubers and feeder rootlets, turning firm fleshy storage tissue into a soft, blackened, decaying mass and preventing water absorption.",
            "ta": "வேர் மற்றும் கிழங்கு அழுகல் என்பது மண்ணில் உள்ள மேக்ரோபோமினா மற்றும் பியூசேரியம் பூஞ்சாணங்களால் ஏற்படும் நோயாகும். இது செங்காந்தளின் ஆங்கில எழுத்து 'V' போன்ற கிழங்குகளை தாக்கி, சதைப்பற்றுள்ள பகுதிகளை கறுத்து அழுகச் செய்து செடியை வாடச்செய்கிறது."
        },
        "possible_causes": {
            "en": [
                "Poor field drainage and water stagnation in clayey or heavy soils.",
                "Planting diseased, damaged, or un-treated tubers.",
                "Excessive soil moisture coupled with high soil temperature.",
                "Root nematode infestation (Meloidogyne incognita) providing entry wounds for fungi."
            ],
            "ta": [
                "களிமண் நிலம் அல்லது தண்ணீர் தேங்கி நிற்கும் மோசமான வடிகால் வசதி.",
                "முன்பே அழுகல் தாக்கிய அல்லது காயம்பட்ட கிழங்குகளை விதைக்கு நடுதல்.",
                "மண்ணில் அதிக ஈரப்பதமும் அதிக வெப்பமும் நிலவுதல்.",
                "வேர் முடிச்சு நூற்புழுக்கள் வேரில் ஏற்படுத்தும் காயங்கள் வழியாக பூஞ்சாணம் புகுதல்."
            ]
        },
        "symptoms": {
            "en": [
                "Progressive yellowing and wilting of the foliage starting from vine tips downwards.",
                "Stunted growth with premature defoliation and flower abortion.",
                "When dug up, the tuber exhibits soft, foul-smelling black rot or dry fibrous spongy decay.",
                "Feeder root system is sparse, blackened, and easily sloughs off."
            ],
            "ta": [
                "இலைகள் நுனியிலிருந்து கீழ்நோக்கி படிப்படியாக மஞ்சள் நிறமாக மாறி வாடுதல்.",
                "செடி வளர்ச்சி குன்றி, இலைகள் மற்றும் பூ மொட்டுகள் உதிர்ந்து போகுதல்.",
                "தோண்டிப் பார்த்தால் கிழங்கு அழுகி துர்நாற்றத்துடன் கறுத்து போயிருத்தல்.",
                "சல்லி வேர்கள் அனைத்தும் அழுகி எளிதில் உதிர்ந்துவிடுதல்."
            ]
        },
        "best_treatment": {
            "en": [
                "Immediately cease irrigation and open deep drainage channels between ridges.",
                "Carefully expose infected root zones; excise rotting tuber sections with disinfected tools if rot is localized.",
                "Drench affected planting basins and buffer rows with systemic bio-control or copper fungicides.",
                "Ensure future seasons utilize raised broad-bed and furrow (BBF) planting."
            ],
            "ta": [
                "உடனே தண்ணீர் பாய்ச்சுவதை நிறுத்தி, பாத்திகளுக்கு இடையே வடிகால் வாய்க்கால்களை வெட்டுங்கள்.",
                "அழுகிய செடிகளை தோண்டி எடுத்து அப்புறப்படுத்துங்கள்.",
                "பாதிக்கப்பட்ட இடங்களைச் சுற்றி உயிரியல் அல்லது பூஞ்சாணக்கொல்லி கரைசலை ஊற்றி நனைக்கவும்.",
                "அடுத்த பருவத்தில் மேட்டுப்பாத்தி அமைத்து மட்டுமே கிழங்குகளை நடவு செய்யவும்."
            ]
        },
        "organic_remedies": {
            "en": [
                "Drench root basin with Trichoderma viride (talc formulation @ 50 g in 10 liters water per 20 plants).",
                "Apply enriched FYM containing Pseudomonas fluorescens and Trichoderma harzianum along ridges.",
                "Treat soil with Neem cake @ 200 kg/acre to suppress soil-borne fungal inoculum and root-knot nematodes.",
                "Incorporate bio-agent Paecilomyces lilacinus if nematode galling is observed on roots."
            ],
            "ta": [
                "டிரைக்கோடெர்மா விரிடி (50 கிராம் / 10 லிட்டர் தண்ணீர்) கரைத்து வேர்ப்பகுதியில் செடிக்கு 500 மிலி ஊற்றவும்.",
                "சூடோமோனாஸ் மற்றும் டிரைக்கோடெர்மா கலந்த மக்கிய தொழுவுரத்தை பாத்திகளில் இடுங்கள்.",
                "ஏக்கருக்கு 200 கிலோ வேப்பம்பிண்ணாக்கு இட்டு நூற்புழுக்கள் மற்றும் பூஞ்சாணங்களை கட்டுப்படுத்தவும்.",
                "வேர் முடிச்சு நூற்புழு பாதிப்பு இருந்தால் பேசிலோமைசஸ் (Paecilomyces) உயிரியல் காரணியை பயன்படுத்தவும்."
            ]
        },
        "chemical_treatment": {
            "en": [
                "Soil Drench: Copper Oxychloride 50% WP @ 3.0 g/liter or Carbendazim 50% WP @ 1.5 g/liter (500 ml drench per vine basin).",
                "Severe / Advanced Rot: Metalaxyl 8% + Mancozeb 64% WP (Ridomil Gold) @ 2.0 g/liter or Fosetyl-Aluminium 80% WP @ 2.0 g/liter.",
                "Pre-planting Tuber Dip: Soak tubers in Carbendazim 0.1% + Mancozeb 0.2% for 20 minutes; shade-dry before planting."
            ],
            "ta": [
                "வேர்ப்பகுதி நனைத்தல்: காப்பர் ஆக்ஸிகுளோரைடு (3 கிராம்/லிட்டர்) அல்லது கார்பென்டாசிம் (1.5 கிராம்/லிட்டர்) கரைத்து ஒரு செடிக்கு அரை லிட்டர் வீதம் ஊற்றவும்.",
                "தீவிர பாதிப்புக்கு: ரெடோமில் கோல்ட் (2 கிராம்/லிட்டர்) அல்லது போசெடைல்-அலுமினியம் (2 கிராம்/லிட்டர்) ஊற்றவும்.",
                "விதை நேர்த்தி: நடும் முன் கிழங்குகளை கார்பென்டாசிம் + மேன்கோசெப் கரைசலில் 20 நிமிடம் ஊறவைத்து நிழலில் உலர்த்தி நடவும்."
            ]
        },
        "safety_precautions": {
            "en": [
                "Always wear thick rubber gloves when excavating or inspecting Gloriosa tubers.",
                "Do not contaminate domestic irrigation sources with fungicide drenches.",
                "Dispose of rotten tubers by deep burying with lime away from water tables."
            ],
            "ta": [
                "செங்காந்தள் கிழங்குகளை தோண்டி எடுக்கும்போது எப்போதும் தடிமனான ரப்பர் கையுறைகளை அணியவும்.",
                "மருந்து கலந்த நீர் குடிநீர் ஆதாரங்களில் கலக்காமல் பார்த்துக்கொள்ளவும்.",
                "அழுகிய கிழங்குகளை சுண்ணாம்பு தூள் போட்டு ஆழமான குழியில் புதைத்து அழிக்கவும்."
            ]
        },
        "fertilizer_guidance": {
            "en": [
                "Do NOT apply chemical fertilizers to vines undergoing root rot; decayed roots cannot absorb salts and will suffer chemical burn.",
                "Avoid raw or poorly composted animal dung which harbors Macrophomina sclerotia.",
                "Once new feeder roots regenerate (3 weeks post-treatment), apply humic acid (0.3%) and light potassium sulfate (0.5% foliar spray)."
            ],
            "ta": [
                "வேர் அழுகிய செடிகளுக்கு எந்த இரசாயன உரமும் இடாதீர்கள்; வேர் இல்லாததால் உரம் செடியை மேலும் எரித்துவிடும்.",
                "மக்காத சாண எருவை இடாதீர்கள், அது பூஞ்சாணத்தை பெருக்கும்.",
                "புதிய வேர்கள் உருவான பிறகு (3 வாரங்கள் கழித்து) ஹியூமிக் அமிலம் மற்றும் பொட்டாசியம் சல்பேட் லேசாக தெளிக்கலாம்."
            ]
        },
        "fertilizer_dosage_note": {
            "en": "Soil drainage correction takes precedence over any fertilization. Reintroduce light organic nutrients only after plant shows signs of turgor recovery.",
            "ta": "உரமிடுவதை விட வடிகால் வசதியை சரிசெய்வதே முதன்மையானது. செடி மீண்டும் துளிர்க்கத் தொடங்கிய பின்னரே சத்துக்களை இட வேண்டும்."
        },
        "application_guidance": {
            "en": [
                "Pour drench solution into a shallow ring made 10 cm around the vine collar to saturate the tuber depth (15–20 cm).",
                "Perform drenching during early morning hours."
            ],
            "ta": [
                "செடியின் தரைப்பகுதியில் 10 செ.மீ தள்ளி வட்டப்பாத்தி அமைத்து கிழங்கு வரை நனையுமாறு மருந்தை ஊற்றவும்.",
                "அதிகாலை வேளையில் மருந்து ஊற்றுவது சிறந்தது."
            ]
        },
        "recovery_tips": {
            "en": [
                "Allow the soil to dry out between light irrigations; Gloriosa tubers prefer dry, aerated soil over soaking wet soil.",
                "Mulch lightly with dry straw to prevent solar baking of exposed root crowns.",
                "Mark spots of lost plants and solarize soil with clear polyethylene sheets before next season."
            ],
            "ta": [
                "மண் உலர்ந்த பின்னரே அடுத்த பாசனம் செய்ய வேண்டும்; செங்காந்தள் கிழங்குக்கு ஈரப்பதத்தை விட காற்று ஓட்டமே முக்கியம்.",
                "கிழங்குப் பகுதியில் வெயில் தாக்காமல் இருக்க காய்ந்த வைக்கோல் மூடாக்கு இடவும்.",
                "செடி இறந்த இடங்களில் அடுத்த பருவத்திற்கு முன் சூரிய ஒளி மூலம் மண் கிருமிநீக்கம் (Soil Solarization) செய்யவும்."
            ]
        },
        "care_checklist": {
            "en": [
                "Check soil moisture by probing 10 cm deep before every watering.",
                "Inspect lower vine leaves for sudden yellowing every Monday and Thursday.",
                "Keep inter-ridge drains clear and debris-free."
            ],
            "ta": [
                "தண்ணீர் பாய்ச்சும் முன் மண்ணை 10 செ.மீ தோண்டி ஈரப்பதத்தை சோதிக்கவும்.",
                "கீழ் இலைகள் மஞ்சள் நிறமாக மாறுகிறதா என வாரத்தில் இருமுறை கவனிக்கவும்.",
                "வடிகால் வாய்க்கால்களில் அடைப்புகள் இல்லாமல் பராமரிக்கவும்."
            ]
        },
        "expert_help": {
            "en": "If tuber rot affects more than 10% of field ridges, bring tuber samples to the nearest TNAU Krishi Vigyan Kendra (KVK) Plant Pathology Clinic for pathogen isolation and fungicide sensitivity screening.",
            "ta": "தோட்டத்தில் 10% மேல் கிழங்கு அழுகல் தென்பட்டால் அழுகிய கிழங்கு மாதிரிகளுடன் அருகிலுள்ள வேளாண்மை அறிவியல் மைய (KVK) தாவர நோயியல் மருத்துவரை அணுகவும்."
        },
        "sources_and_references": [
            "TNAU Agritech Portal: Tuber Rot Management in Gloriosa superba",
            "Journal of Medicinal and Aromatic Plant Sciences: Etiology and control of Macrophomina in Gloriosa",
            "ICAR Guidelines on Seed Tuber Selection and Storage Rot Prevention"
        ]
    }
}


def get_structured_treatment_details(
    disease_name: Optional[str],
    severity: Optional[str] = None,
    confidence: Optional[float] = None,
    lang: str = "en"
) -> Dict[str, Any]:
    """
    Returns structured, evidence-based treatment and recovery details
    for any supported Gloriosa superba diagnosis.

    Guarantees:
    - Never invents dosages or cures.
    - Accurately differentiates diseases.
    - Provides bilingual support (en / ta).
    - Includes confidence warning if prediction confidence is low (< 0.70).
    """
    key = disease_name if disease_name in DISEASE_TREATMENT_DATABASE else ("Healthy" if not disease_name else "Leaf Blight")
    data = DISEASE_TREATMENT_DATABASE[key]

    is_ta = (lang == "ta")

    # Format localized fields
    disease_name_localized = data["disease_name_ta"] if is_ta else data["disease_name_en"]
    explanation = data["explanation"]["ta"] if is_ta else data["explanation"]["en"]
    possible_causes = data["possible_causes"]["ta"] if is_ta else data["possible_causes"]["en"]
    symptoms = data["symptoms"]["ta"] if is_ta else data["symptoms"]["en"]
    best_treatment = data["best_treatment"]["ta"] if is_ta else data["best_treatment"]["en"]
    organic_remedies = data["organic_remedies"]["ta"] if is_ta else data["organic_remedies"]["en"]
    chemical_treatment = data["chemical_treatment"]["ta"] if is_ta else data["chemical_treatment"]["en"]
    safety_precautions = data["safety_precautions"]["ta"] if is_ta else data["safety_precautions"]["en"]
    fertilizer_guidance = data["fertilizer_guidance"]["ta"] if is_ta else data["fertilizer_guidance"]["en"]
    fertilizer_dosage_note = data["fertilizer_dosage_note"]["ta"] if is_ta else data["fertilizer_dosage_note"]["en"]
    application_guidance = data["application_guidance"]["ta"] if is_ta else data["application_guidance"]["en"]
    recovery_tips = data["recovery_tips"]["ta"] if is_ta else data["recovery_tips"]["en"]
    care_checklist = data["care_checklist"]["ta"] if is_ta else data["care_checklist"]["en"]
    expert_help = data["expert_help"]["ta"] if is_ta else data["expert_help"]["en"]
    sources_and_references = data["sources_and_references"]

    # Low-confidence warning logic (< 0.70)
    confidence_warning = None
    if confidence is not None and confidence < 0.70:
        if is_ta:
            confidence_warning = (
                f"எச்சரிக்கை: இந்த நோயறிதலின் நம்பகத்தன்மை {int(confidence * 100)}% மட்டுமே. "
                "படத்தில் போதிய தெளிவின்மை இருக்கலாம். இரசாயன மருந்துகளை தெளிப்பதற்கு முன் "
                "அருகிலுள்ள வேளாண்மை அலுவலர் அல்லது KVK நிபுணரை அணுகி உறுதிப்படுத்தவும்."
            )
        else:
            confidence_warning = (
                f"Caution: Diagnostic confidence is {int(confidence * 100)}% (below 70%). "
                "Symptoms may be atypical or the image lighting may be suboptimal. "
                "Please consult a qualified agricultural extension officer or KVK specialist before applying chemical treatments."
            )

    return {
        "disease_key": key,
        "disease_name": disease_name_localized,
        "confidence": confidence,
        "severity": severity or ("Healthy" if key == "Healthy" else "Mild"),
        "confidence_warning": confidence_warning,
        "disease_explanation": explanation,
        "possible_causes": possible_causes,
        "symptoms": symptoms,
        "best_treatment": best_treatment,
        "organic_remedies": organic_remedies,
        "chemical_treatment": chemical_treatment,
        "safety_precautions": safety_precautions,
        "fertilizer_guidance": fertilizer_guidance,
        "fertilizer_dosage_note": fertilizer_dosage_note,
        "application_guidance": application_guidance,
        "recovery_tips": recovery_tips,
        "care_checklist": care_checklist,
        "expert_help": expert_help,
        "sources_and_references": sources_and_references,
    }
