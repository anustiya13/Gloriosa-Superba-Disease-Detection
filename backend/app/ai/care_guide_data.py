# ============================================================
# ai/care_guide_data.py
#
# Comprehensive, evidence-based agronomic care guide for
# Gloriosa superba (செங்காந்தள் / கண்வலிக்கிழங்கு).
#
# References:
# - Tamil Nadu Agricultural University (TNAU) Agritech Portal – Medicinal Plants
# - ICAR Indian Institute of Horticultural Research (IIHR)
# - National Medicinal Plants Board (NMPB) Agro-techniques
# ============================================================

from typing import Dict, Any

CARE_GUIDE_DATA: Dict[str, Any] = {
    "title": {
        "en": "Gloriosa superba Plant Care Guide",
        "ta": "செங்காந்தள் (Gloriosa superba) பயிர் பராமரிப்பு வழிகாட்டி"
    },
    "subtitle": {
        "en": "Evidence-based cultivation, nutrition, trellising, protection, and toxicity safety guidelines for Glory Lily growers.",
        "ta": "செங்காந்தள் பயிருக்கான அறிவியல் பூர்வ சாகுபடி, உர மேலாண்மை, பந்தல் பராமரிப்பு, நோய் தடுப்பு மற்றும் நச்சுப் பாதுகாப்பு வழிகாட்டி."
    },
    "toxicity_alert": {
        "title": {
            "en": "CRITICAL TOXICITY WARNING (Colchicine Hazard)",
            "ta": "முக்கிய நச்சு எச்சரிக்கை (கோல்ச்சிசின் ஆபத்து)"
        },
        "content": {
            "en": "Every organ of Gloriosa superba—especially the V-shaped tubers (0.3–0.9% alkaloid content) and ripe seeds (up to 0.9%)—contains the potent, lethal alkaloid COLCHICINE. Ingestion of even minute quantities of tubers (often mistaken for wild sweet potato) causes severe cellular damage, multiorgan failure, and can be fatal within hours. Always wear protective rubber or nitrile gloves when handling tubers, planting, or pruning. Keep children, grazing livestock, and pets strictly away from field plots. Wash hands thoroughly with soap after touching plants. Never chew or consume any part.",
            "ta": "செங்காந்தள் செடியின் அனைத்து பாகங்களிலும்—குறிப்பாக 'V' வடிவ கிழங்குகள் (0.3-0.9% ஆல்கலாய்டு) மற்றும் விதைகளில் (0.9% வரை)—'கோல்ச்சிசின்' (Colchicine) என்ற கொடிய நச்சு ஆல்கலாய்டு உள்ளது. கிழங்கை சாப்பிட்டால் கடுமையான உடல் உறுப்பு செயலிழப்பு ஏற்பட்டு உயிரிழப்பு நேரிடலாம். கிழங்குகளை நடும்போதும், கவாத்து செய்யும்போதும் எப்போதும் தடிமனான கையுறை அணியவும். குழந்தைகள், ஆடு மாடுகள் மற்றும் செல்லப்பிராணிகளை பயிர் அருகே விடாதீர்கள். செடியை தொட்ட பின் கைகளை சோப்பினால் நன்கு கழுவவும். எந்த பாகத்தையும் சாப்பிடவோ சுவைக்கவோ கூடாது."
        }
    },
    "sections": [
        {
            "id": "sunlight_climate",
            "icon": "Sun",
            "title": {
                "en": "Sunlight & Growing Conditions",
                "ta": "சூரிய ஒளி மற்றும் தட்பவெப்ப நிலை"
            },
            "points": {
                "en": [
                    "Sunlight: Full direct sunlight (6 to 8 hours daily). Gloriosa superba is a tropical heliophyte; shade causes spindly, fragile vine growth with poor flowering and low capsule set.",
                    "Temperature: Optimal day temperatures range between 25°C and 35°C. The plant thrives in warm tropical plains. Temperatures below 15°C induce premature tuber dormancy.",
                    "Rainfall & Humidity: Annual rainfall of 700–1200 mm is ideal. Excessive, unbroken monsoon cloud cover increases vulnerability to foliar blight (Alternaria alternata).",
                    "Elevation: Successfully cultivated from sea level up to 600 meters above mean sea level."
                ],
                "ta": [
                    "சூரிய ஒளி: தினமும் 6 முதல் 8 மணி நேரம் முழு நேர நேரடி சூரிய ஒளி தேவை. நிழலில் பயிரிட்டால் செடிகள் மெலிந்து, பூக்களின் எண்ணிக்கை குறைந்துவிடும்.",
                    "வெப்பநிலை: 25°C முதல் 35°C வரையிலான வெப்பம் மிகச் சிறந்தது. 15°C கீழே குளிர் நிலவினால் செடி முன்கூட்டியே வளர்ச்சி குன்றி கிழங்கு உறக்க நிலைக்கு சென்றுவிடும்.",
                    "மழை அளவு: ஆண்டுக்கு 700 - 1200 மி.மீ மழை போதுமானது. தொடர் மேகமூட்டம் இருந்தால் இலை கருகல் நோய் தாக்கும் வாய்ப்பு அதிகம்.",
                    "உயரம்: கடல் மட்டத்திலிருந்து 600 மீட்டர் உயரம் வரையிலான சமவெளி பகுதிகளில் வெற்றிகரமாக வளரும்."
                ]
            }
        },
        {
            "id": "watering_drainage",
            "icon": "Droplets",
            "title": {
                "en": "Watering & Field Drainage",
                "ta": "நீர் பாசனம் மற்றும் வடிகால் வசதி"
            },
            "points": {
                "en": [
                    "Moisture Requirements: Gloriosa superba requires moderate soil moisture. Avoid both drought stress during flowering and saturated conditions around tuber beds.",
                    "Waterlogging Sensitivity: EXTREMELY sensitive to water stagnation. Standing water for more than 24 hours triggers catastrophic tuber and root rot (Macrophomina and Fusarium).",
                    "Irrigation Method: Drip irrigation with inline drippers (2–4 liters/hour) is strongly recommended over overhead sprinklers or furrow flooding.",
                    "Irrigation Frequency: Water once every 4 to 6 days during vegetative growth; increase to every 3 to 4 days during flowering and capsule filling; withhold irrigation completely 15 days prior to tuber harvest."
                ],
                "ta": [
                    "ஈரப்பதம்: மிதமான மண் ஈரப்பதம் அவசியம். பூக்கும் பருவத்தில் வறட்சி ஏற்படக் கூடாது, அதே சமயம் அதிக நீரும் இருக்கக் கூடாது.",
                    "நீர் தேங்குதல்: தண்ணீர் தேங்கி நிற்பதை செங்காந்தள் துளியும் தாங்காது. 24 மணி நேரத்திற்கு மேல் நீர் தேங்கினால் கிழங்கு அழுகிவிடும்.",
                    "பாசன முறை: சொட்டு நீர் பாசன முறையே மிகச் சிறந்தது. தெளிப்பு நீர் பாசனம் இலைகளில் பூஞ்சாணத்தை உண்டாக்கும் என்பதால் தவிர்க்கவும்.",
                    "பாசன இடைவெளி: வளர்ச்சிப் பருவத்தில் 4-6 நாட்களுக்கு ஒருமுறை; பூ மற்றும் காய் பிடிக்கும் போது 3-4 நாட்களுக்கு ஒருமுறை; அறுவடைக்கு 15 நாட்களுக்கு முன் பாசனத்தை முற்றிலும் நிறுத்த வேண்டும்."
                ]
            }
        },
        {
            "id": "soil_preparation",
            "icon": "Layers",
            "title": {
                "en": "Soil Requirements & Bed Preparation",
                "ta": "மண் தேவை மற்றும் நிலம் தயாரித்தல்"
            },
            "points": {
                "en": [
                    "Soil Type: Well-drained red sandy loam, red loamy soil, or light alluvial soils with high porosity and good aeration. Heavy, sticky black clay soils are unsuitable.",
                    "Soil pH: Optimal pH range is 6.0 to 7.0 (slightly acidic to neutral). Highly alkaline soils (> 8.0) limit micronutrient availability and reduce alkaloid accumulation.",
                    "Bed System: Plant on raised ridges (height 30–40 cm) or broad beds with deep inter-ridge furrows to facilitate gravity drainage during heavy downpours.",
                    "Tuber Planting Depth: Place bifurcated V-shaped tubers horizontally at a depth of 6 to 8 cm, with dormant buds pointing upwards, spaced 60 cm x 45 cm or 60 cm x 60 cm apart."
                ],
                "ta": [
                    "மண் வகை: நல்ல வடிகால் வசதியுள்ள செம்மண், மணல் கலந்த செம்பொறை மண் அல்லது வண்டல் மண் சிறந்தது. நீர் தேங்கும் களிமண் நிலங்கள் உகந்தவை அல்ல.",
                    "மண் கார அமில நிலை: pH 6.0 முதல் 7.0 வரை இருப்பது மிகச் சிறந்தது.",
                    "பாத்தி அமைப்பு: 30-40 செ.மீ உயரமுள்ள மேட்டுப் பாத்திகள் அல்லது பார் அமைத்து நடவு செய்ய வேண்டும். இது மழைக்காலத்தில் வடிநீரை எளிதில் வெளியேற்றும்.",
                    "கிழங்கு நடும் ஆழம்: 'V' வடிவ விதை கிழங்குகளை 6 முதல் 8 செ.மீ ஆழத்தில், கண் முளைகள் மேல்நோக்கி இருக்கும்படி கிடத்தி 60 x 45 செ.மீ இடைவெளியில் நடவும்."
                ]
            }
        },
        {
            "id": "trellising_support",
            "icon": "GitFork",
            "title": {
                "en": "Trellising & Climbing Support",
                "ta": "பந்தல் அமைப்பு மற்றும் தாங்கு கம்பு பராமரிப்பு"
            },
            "points": {
                "en": [
                    "Climbing Nature: Gloriosa superba is an herbaceous climber that attaches to supports using modified leaf tips (cirrhose tendrils). Without support, vines crawl on wet ground and rapidly rot.",
                    "Trellis Structure: Erect a sturdy pandal or GI wire trellis system at 1.5 to 1.8 meters height using concrete or treated eucalyptus/bamboo poles along crop rows.",
                    "Shooting Training: As soon as young vines emerge (15–20 days after planting), train each shoot onto coconut fiber twine or GI wire until leaf tendrils anchor firmly.",
                    "Canopy Aeration: Maintain uniform spacing on wires so sunlight penetrates all tiers of foliage and humidity remains below fungal sporulation thresholds."
                ],
                "ta": [
                    "ஏறும் தன்மை: செங்காந்தள் இலைகளின் நுனியில் உள்ள சுருள் பற்றுக்கம்பிகள் மூலம் ஏறும் கொடி வகையாகும். பந்தல் இல்லையெனில் கொடிகள் தரையில் விழுந்து அழுகிவிடும்.",
                    "பந்தல் அமைப்பு: கான்கிரீட் அல்லது தைல மரக் கம்பங்களை நட்டு 1.5 முதல் 1.8 மீட்டர் உயரத்தில் ஜி.ஐ கம்பிகளால் பந்தல் அமைக்க வேண்டும்.",
                    "கொடிகளை ஏற்றுதல்: கிழங்கு முளைத்து 15-20 நாட்களில் கொடிகளை சணல் கயிறு மூலம் பந்தல் கம்பிக்கு ஏற்றிவிட வேண்டும்.",
                    "காற்று ஓட்டம்: கொடிகள் ஒன்றோடொன்று பின்னாமல் பந்தலில் சீராக படரவிட்டு, இலைகளுக்குள் காற்று மற்றும் வெளிச்சம் செல்ல வழிவகை செய்யவும்."
                ]
            }
        },
        {
            "id": "fertilizer_nutrition",
            "icon": "FlaskConical",
            "title": {
                "en": "Fertilizer Schedule & Nutrition Management",
                "ta": "உர அட்டவணை மற்றும் ஊட்டச்சத்து மேலாண்மை"
            },
            "points": {
                "en": [
                    "Basal Organic Nutrition: Apply 25 tonnes/ha (approx. 10 tonnes/acre) of well-decomposed Farmyard Manure (FYM) or 2 tonnes/acre vermicompost during final land ploughing.",
                    "Chemical NPK (TNAU Recommendation): Apply 120:50:75 kg N:P2O5:K2O per hectare.",
                    "Split Schedule: Basal dose: 40:50:25 kg NPK/ha. First top dressing at 30 DAP: 40 kg N and 25 kg K2O/ha. Second top dressing at 60 DAP (flowering peak): 40 kg N and 25 kg K2O/ha.",
                    "Potassium Importance: Adequate potassium enhances cell wall lignification, prevents premature vine collapse, and maximizes colchicine seed content.",
                    "Micronutrients: Foliar spray of 0.5% Zinc Sulfate + 0.2% Borax at flowering (45 and 60 DAP) significantly improves pollen viability, hand pollination success, and pod filling.",
                    "Biofertilizers: Azospirillum (2 kg/acre), Phosphobacteria (2 kg/acre), and AM Fungi (Glomus mosseae @ 5 kg/acre) promote vigorous rooting and phosphorus uptake."
                ],
                "ta": [
                    "அடி உரம்: கடைசி உழவின் போது ஏக்கருக்கு 10 டன் மக்கிய தொழுவுரம் அல்லது 2 டன் மண்புழு உரம் இட்டு உழ வேண்டும்.",
                    "இரசாயன உர அளவு (TNAU பரிந்துரை): ஹெக்டேருக்கு 120:50:75 கிலோ தழை, மணி மற்றும் சாம்பல் சத்து (NPK).",
                    "பிரித்து இடும் முறை: அடியுரமாக 40:50:25 கிலோ NPK. நட்ட 30-வது நாளில்: 40 கிலோ N மற்றும் 25 கிலோ K. நட்ட 60-வது நாளில் (பூக்கும் பருவம்): 40 கிலோ N மற்றும் 25 கிலோ K.",
                    "சாம்பல் சத்து (பொட்டாஷ்): இது இலைகளின் செல் சுவரை பலப்படுத்தி நோய் தாக்குதலை குறைப்பதுடன், விதைகளில் மருத்துவ சத்தை கூட்டுகிறது.",
                    "நுண்ணூட்ட உரம்: பூக்கும் பருவத்தில் துத்தநாக சல்பேட் (0.5%) மற்றும் போராக்ஸ் (0.2%) இலைகளில் தெளிப்பது காய் பிடிக்க மிகவும் உதவும்.",
                    "உயிரியல் உரங்கள்: அசோஸ்பைரில்லம் (2 கிலோ), பாஸ்போபாக்டீரியா (2 கிலோ) மற்றும் மைக்கோரைசா (5 கிலோ) வேர்ப்பகுதியில் இடுவது சத்துக்களை உறிஞ்ச உதவும்."
                ]
            }
        },
        {
            "id": "weed_hygiene",
            "icon": "Scissors",
            "title": {
                "en": "Weed Management & Field Hygiene",
                "ta": "களை கட்டுப்பாடு மற்றும் பண்ணை தூய்மை"
            },
            "points": {
                "en": [
                    "Shallow Weeding: Feeder roots and budding tubers lie just 5–10 cm below the soil surface. Use shallow hand-hoeing only; deep mechanical cultivation damages growing tubers.",
                    "Weeding Schedule: Keep beds clean during the first 60 days. Once the vine canopy covers the trellis, shade suppression naturally inhibits weed emergence.",
                    "Organic Mulching: Spread a 5 cm layer of coir pith, paddy straw, or dry sugarcane trash over ridges to retain moisture, suppress weeds, and moderate soil temperatures.",
                    "Sanitation: Remove dropped senescent leaves and blighted debris weekly to eliminate overwintering fungal spores."
                ],
                "ta": [
                    "மேலோட்டமான களை எடுத்தல்: செங்காந்தளின் வேர்கள் மற்றும் புதிய கிழங்குகள் 5-10 செ.மீ ஆழத்திலேயே இருக்கும். ஆழமாக கொத்தாமல் கைகளால் மேலோட்டமாக மட்டுமே களை எடுக்க வேண்டும்.",
                    "களை எடுக்கும் காலம்: நட்ட முதல் 60 நாட்களுக்குள் பாத்திகளில் களைகள் இல்லாமல் தூய்மையாக வைத்திருக்க வேண்டும்.",
                    "மூடாக்கு போடுதல்: தென்னை நார் கழிவு அல்லது காய்ந்த வைக்கோலை பாத்திகளில் மூடாக்காக பரப்பினால் களைகள் கட்டுப்படுவதோடு மண் ஈரப்பதம் காக்கப்படும்.",
                    "வயல் தூய்மை: காய்ந்து கீழே விழும் இலைகள் மற்றும் கருகிய பாகங்களை வாரம் ஒருமுறை அகற்றி வயலுக்கு வெளியே அப்புறப்படுத்துங்கள்."
                ]
            }
        },
        {
            "id": "pest_disease_prevention",
            "icon": "ShieldAlert",
            "title": {
                "en": "Proactive Pest & Disease Prevention",
                "ta": "முன்னெச்சரிக்கை நோய் மற்றும் பூச்சி தடுப்பு முறைகள்"
            },
            "points": {
                "en": [
                    "Tuber Selection: Plant only firm, healthy, bifurcated tubers with visible growing eyes. Reject tubers showing soft discolored rot or cuts.",
                    "Pre-Planting Tuber Treatment: Soak tubers for 20 minutes in a solution of Trichoderma viride (4 g/liter) or Carbendazim 0.1% (1 g/liter) to protect against soil-borne collar rot.",
                    "Vector Monitoring: Install yellow sticky traps (15–20 per acre) at trellis height to intercept aphids and thrips that vector mosaic potyviruses.",
                    "Biocontrol Foliar Spray: Spray Bacillus subtilis (2 g/L) or Pseudomonas fluorescens (Pf1 @ 2 g/L) at 30 and 60 DAP to prevent foliar Alternaria blight.",
                    "Lily Caterpillar & Thrips: If leaf-eating caterpillars (Polytela gloriosae) or thrips appear, spray Neem Seed Kernel Extract (NSKE 5%) or Spinosad 45% SC @ 0.3 ml/liter."
                ],
                "ta": [
                    "விதை கிழங்கு தேர்வு: அழுகல் அல்லது காயங்கள் இல்லாத, முளைப்பு கண் உள்ள நல்ல திடமான 'V' வடிவ கிழங்குகளை மட்டுமே தேர்ந்தெடுக்கவும்.",
                    "விதை நேர்த்தி: நடும் முன் கிழங்குகளை டிரைக்கோடெர்மா விரிடி (4 கிராம்/லிட்டர்) அல்லது கார்பென்டாசிம் (1 கிராம்/லிட்டர்) கரைசலில் 20 நிமிடம் ஊறவைத்து நிழலில் உலர்த்தி நடவும்.",
                    "பூச்சி கண்காணிப்பு: வைரஸ் நோயை பரப்பும் அசுவினி மற்றும் இலைப்பேன்களை கண்காணிக்க ஏக்கருக்கு 15-20 மஞ்சள் ஒட்டும் பொறிகளை பந்தலில் கட்டவும்.",
                    "உயிரியல் தெளிப்பு: பேசில்லஸ் சப்டிலிஸ் அல்லது சூடோமோனாஸ் (2 கிராம்/லிட்டர்) நட்ட 30 மற்றும் 60-வது நாட்களில் இலைகளில் தெளிக்கவும்.",
                    "செங்காந்தள் கம்பளிப்புழு கட்டுப்பாடு: இலைகளை தின்னும் புழுக்கள் (Polytela gloriosae) தென்பட்டால் வேப்பங்கொட்டை சாறு (5%) அல்லது ஸ்பைனோசாட் (0.3 மிலி/லிட்டர்) தெளிக்கவும்."
                ]
            }
        },
        {
            "id": "early_warning_signs",
            "icon": "AlertCircle",
            "title": {
                "en": "Early Warning Signs to Monitor",
                "ta": "கவனிக்க வேண்டிய ஆரம்ப எச்சரிக்கை அறிகுறிகள்"
            },
            "points": {
                "en": [
                    "Yellowing Lower Leaves: First signal of root waterlogging or early fungal collar rot at the soil line.",
                    "Circular Spots with Rings: Initial stage of Alternaria leaf blight; act immediately before lesion area exceeds 5%.",
                    "Vine Tip Wilting at Mid-day: Indicates root breakage, nematode galling, or underground tuber decay.",
                    "Mottled / Distorted Young Leaves: Symptom of aphid-transmitted stripe mosaic potyvirus; isolate and rogue immediately.",
                    "Chewed Leaf Margins: Nocturnal feeding by Polytela caterpillars; inspect plants under flashlight in late evening."
                ],
                "ta": [
                    "கீழ் இலைகள் மஞ்சள் நிறமாதல்: வேர்ப்பகுதியில் நீர் தேங்குதல் அல்லது தண்டு அழுகலின் ஆரம்ப அறிகுறி.",
                    "வளைய வடிவிலான பழுப்பு புள்ளிகள்: ஆல்டர்நேரியா இலை கருகல் நோயின் ஆரம்பம்; உடனே நடவடிக்கை எடுக்கவும்.",
                    "நண்பகலில் கொடி நுனி வாடி தொங்குதல்: வேர் அழுகல் அல்லது நூற்புழு தாக்குதலின் அறிகுறி.",
                    "தளிர்களில் பச்சை-மஞ்சள் தேமல் வரிகள்: வைரஸ் நோய் தாக்கம்; அந்த செடியை உடனே வேரோடு அகற்றவும்.",
                    "இலை விளிம்புகள் கடிக்கப்பட்டிருத்தல்: செங்காந்தள் கம்பளிப்புழுக்களின் இரவு நேர தீனி; இரவில் டார்ச் அடித்து பார்த்து புழுக்களை அப்புறப்படுத்தவும்."
                ]
            }
        },
        {
            "id": "care_calendar",
            "icon": "Calendar",
            "title": {
                "en": "Daily, Weekly & Monthly Routine Care Schedule",
                "ta": "தினசரி, வாராந்திர மற்றும் மாதாந்திர பராமரிப்பு அட்டவணை"
            },
            "points": {
                "en": [
                    "DAILY ROUTINE (During Flowering): Walk rows between 8:00 AM and 11:00 AM to perform hand pollination. Brush golden pollen from anthers onto the receptive stigma of open flowers for high capsule set. Check drip laterals for blockages.",
                    "WEEKLY ROUTINE: Scout lower canopy on all rows for leaf blight spots. Gently tie new climbing shoot tips to the overhead GI wire. Clean inter-ridge drainage furrows. Verify sticky trap adhesive.",
                    "MONTHLY ROUTINE: Apply scheduled top-dressing fertilizers (NPK splits at 30 and 60 DAP). Apply bio-control drench (Pseudomonas/Trichoderma). Inspect pod filling; prop sagging trellis sections with wooden stays.",
                    "END-OF-SEASON ROUTINE (160–180 DAP): Harvest mature dry capsules when they turn golden-brown. Dry seeds on clean tarpaulins in shade. Withhold water for 15 days, then carefully excavate dormant seed tubers for storage."
                ],
                "ta": [
                    "தினசரி பராமரிப்பு (பூக்கும் காலம்): காலை 8:00 முதல் 11:00 மணிக்குள் பூக்களுக்கு கை மகரந்த சேர்க்கை செய்யவும். மலர்ந்த பூக்களின் மகரந்த தூளை எடுத்து சூல்முடியில் தடவினால் அதிக காய்கள் பிடிக்கும். சொட்டு நீர் குழாய்களை சரிபார்க்கவும்.",
                    "வாராந்திர பராமரிப்பு: கீழ் இலைகளில் புள்ளிகள் உள்ளதா என கண்காணிக்கவும். புதிய தளிர்களை பந்தல் கம்பியில் ஏற்றிவிடவும். வடிநீர் வாய்க்கால்களை தூர்வாரவும்.",
                    "மாதாந்திர பராமரிப்பு: 30 மற்றும் 60-வது நாட்களில் பரிந்துரைக்கப்பட்ட NPK மேலுரங்களை இடவும். சூடோமோனாஸ் கரைசலை வேர்ப்பகுதியில் ஊற்றவும். காய் பாரத்தால் பந்தல் தொய்வடையாமல் முட்டுக் கம்புகள் கொடுக்கவும்.",
                    "பருவ இறுதி பராமரிப்பு (160-180 நாட்கள்): காய்கள் பொன்னிறமாக முற்றியவுடன் அறுவடை செய்து நிழலில் உலர்த்தி விதைகளை பிரிக்கவும். 15 நாட்கள் நீர் பாய்ச்சாமல் விட்டு கிழங்குகளை காயமின்றி தோண்டி எடுக்கவும்."
                ]
            }
        }
    ]
}


def get_care_guide(lang: str = "en") -> Dict[str, Any]:
    """
    Returns localized care guide data for Gloriosa superba.
    """
    is_ta = (lang == "ta")
    sections_localized = []

    for s in CARE_GUIDE_DATA["sections"]:
        sections_localized.append({
            "id": s["id"],
            "icon": s["icon"],
            "title": s["title"]["ta"] if is_ta else s["title"]["en"],
            "points": s["points"]["ta"] if is_ta else s["points"]["en"],
        })

    return {
        "title": CARE_GUIDE_DATA["title"]["ta"] if is_ta else CARE_GUIDE_DATA["title"]["en"],
        "subtitle": CARE_GUIDE_DATA["subtitle"]["ta"] if is_ta else CARE_GUIDE_DATA["subtitle"]["en"],
        "toxicity_alert": {
            "title": CARE_GUIDE_DATA["toxicity_alert"]["title"]["ta"] if is_ta else CARE_GUIDE_DATA["toxicity_alert"]["title"]["en"],
            "content": CARE_GUIDE_DATA["toxicity_alert"]["content"]["ta"] if is_ta else CARE_GUIDE_DATA["toxicity_alert"]["content"]["en"],
        },
        "sections": sections_localized,
    }
