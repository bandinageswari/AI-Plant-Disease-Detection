"""Bilingual (Telugu & English) crop disease catalog aligned with PlantVillage & PlantDoc classes."""

from typing import Dict, List

DISEASE_CATALOG: Dict[str, dict] = {
    "rice_leaf_blast": {
        "disease_id": "rice_leaf_blast",
        "crop_en": "Rice (Paddy)",
        "crop_te": "వరి (Rice)",
        "disease_en": "Rice Leaf Blast",
        "disease_te": "వరి అగ్గితెగులు (Leaf Blast)",
        "is_healthy": False,
        "severity": "High",
        "severity_te": "ఎక్కువ (తీవ్రం)",
        "visual_signature": {
            "lesion_hue": "brown_gray_spindle",
            "yellow_halo": 0.35,
            "brown_spots": 0.75,
            "white_powdery": 0.1,
            "green_ratio": 0.45,
        },
        "summary_te": "వరి ఆకులపై నూలు కండె ఆకారంలో బూడిద రంగు మచ్చలు కనిపిస్తున్నాయి. ఇది పైరికులారియా ఒరైజే అనే శిలీంధ్రం వల్ల వచ్చే అగ్గితెగులు.",
        "summary_en": "Spindle-shaped gray-centered lesions with brown borders indicate Rice Leaf Blast caused by Magnaporthe oryzae.",
        "symptoms_te": [
            "ఆకులపై మధ్యలో బూడిద లేదా తెలుపు రంగుతో, అంచులు గోధుమ రంగులో ఉండే కండె ఆకారపు మచ్చలు.",
            "తెగులు ఎక్కువైతే మచ్చలు కలిసిపోయి ఆకు పూర్తిగా ఎండిపోయినట్లు (అగ్గి కాలినట్లు) కనిపిస్తుంది.",
            "నత్రజని ఎరువు ఎక్కువగా వేసిన పొలాల్లో వేగంగా వ్యాపిస్తుంది.",
        ],
        "symptoms_en": [
            "Diamond or spindle-shaped lesions with whitish-gray centers and dark brown margins.",
            "Lesions coalesce under humid conditions, giving a scorched appearance.",
        ],
        "treatment_organic_te": [
            "సూడోమోనాస్ ఫ్లోరోసెన్స్ (Pseudomonas fluorescens) @ 10 గ్రా/లీటర్ నీటికి కలిపి పిచికారీ చేయండి.",
            "వేప నూనె (3 ml/లీటర్) లేదా పంచగవ్య 3% ద్రావణాన్ని ప్రారంభ దశలో చల్లండి.",
        ],
        "treatment_chemical_te": [
            "ట్రైసైక్లాజోల్ (Tricyclazole 75% WP) @ 0.6 గ్రా/లీటర్ నీటికి లేదా ఐసోప్రోథియోలేన్ @ 1.5 మి.లీ/లీటర్ కలిపి పిచికారీ చేయండి.",
            "తీవ్రత ఎక్కువగా ఉంటే 10-12 రోజుల తర్వాత అజోక్సిస్ట్రోబిన్ + డైఫెనోకోనజోల్ @ 1 మి.లీ/లీటర్ వాడండి.",
        ],
        "treatment_en": [
            "Spray Tricyclazole 75% WP @ 0.6 g/L or Isoprothiolane 40% EC @ 1.5 mL/L water.",
            "Organic option: Pseudomonas fluorescens @ 10 g/L foliar spray.",
        ],
        "prevention_te": [
            "నత్రజని (యూరియా) ఎరువులను విడతలవారీగా మాత్రమే వేయండి; అధిక మోతాదు తగ్గించండి.",
            "తెగులు తట్టుకునే రకాలు (MTU-1010, BPT-5204 జాగ్రత్తలతో లేదా నెల్లూరు మసూరి) సాగు చేయండి.",
            "పొలంలో కలుపు మొక్కలు లేకుండా శుభ్రంగా ఉంచండి మరియు నీటి నిల్వను నియంత్రించండి.",
        ],
        "prevention_en": [
            "Avoid excessive nitrogen fertilizer and split urea applications.",
            "Maintain weed-free bunds and avoid prolonged leaf wetness.",
        ],
        "rag_sources": [
            "ANGRAU Rice Advisory Bulletin",
            "ICAR-IIRR Pest & Disease Management Guide",
        ],
    },
    "rice_brown_spot": {
        "disease_id": "rice_brown_spot",
        "crop_en": "Rice (Paddy)",
        "crop_te": "వరి (Rice)",
        "disease_en": "Rice Brown Spot",
        "disease_te": "వరి గోధుమ మచ్చ తెగులు (Brown Spot)",
        "is_healthy": False,
        "severity": "Moderate",
        "severity_te": "మధ్యస్థం",
        "visual_signature": {
            "lesion_hue": "dark_brown_oval",
            "yellow_halo": 0.55,
            "brown_spots": 0.85,
            "white_powdery": 0.05,
            "green_ratio": 0.50,
        },
        "summary_te": "వరి ఆకులపై చిన్న గోధుమ రంగు గుండ్రటి లేదా అండాకార మచ్చలు చుట్టూ పసుపు వలయంతో కనిపిస్తున్నాయి. పోషక లోపం ఉన్న పొలాల్లో ఇది ఎక్కువ.",
        "summary_en": "Circular to oval dark brown spots with yellow halos caused by Bipolaris oryzae, often linked to potassium or silicon deficiency.",
        "symptoms_te": [
            "ఆకులపై నువ్వు గింజల ఆకారంలో ముదురు గోధుమ రంగు మచ్చలు.",
            "మచ్చల చుట్టూ లేత పసుపు రంగు వలయం (Halo) కనిపిస్తుంది.",
        ],
        "symptoms_en": [
            "Sesame-seed-shaped dark brown spots across leaves and glumes.",
            "Yellow halo surrounding mature lesions.",
        ],
        "treatment_organic_te": [
            "బూడిద లేదా పొటాష్ సమృద్ధిగా ఉండే జీవ ఎరువులు వేయండి; నీమ్ ఆయిల్ 3 ml/L పిచికారీ చేయండి.",
        ],
        "treatment_chemical_te": [
            "మాంకోజెబ్ (Mancozeb 75% WP) @ 2.5 గ్రా/లీటర్ లేదా ప్రాపికోనజోల్ @ 1 మి.లీ/లీటర్ నీటికి కలిపి చల్లండి.",
        ],
        "treatment_en": [
            "Spray Mancozeb 75% WP @ 2.5 g/L or Propiconazole 25% EC @ 1 mL/L.",
        ],
        "prevention_te": [
            "పొటాష్ (MOP) మరియు జింక్ లోపం లేకుండా సమతుల్య ఎరువులు వేయండి.",
            "విత్తన శుద్ధి కార్బెండజిమ్ లేదా ట్రైకోడెర్మాతో చేయండి.",
        ],
        "prevention_en": [
            "Correct potassium and zinc deficiencies in soil.",
            "Use healthy certified seed with Trichoderma seed treatment.",
        ],
        "rag_sources": ["PJTSAU Paddy Crop Protection Manual"],
    },
    "tomato_early_blight": {
        "disease_id": "tomato_early_blight",
        "crop_en": "Tomato",
        "crop_te": "టమాటా (Tomato)",
        "disease_en": "Tomato Early Blight",
        "disease_te": "టమాటా తొలి ఆకుమాడు తెగులు (Early Blight)",
        "is_healthy": False,
        "severity": "Moderate",
        "severity_te": "మధ్యస్థం",
        "visual_signature": {
            "lesion_hue": "concentric_brown_yellow",
            "yellow_halo": 0.70,
            "brown_spots": 0.80,
            "white_powdery": 0.05,
            "green_ratio": 0.48,
        },
        "summary_te": "టమాటా కింది ఆకులపై వలయాకారపు (టార్గెట్ బోర్డు లాంటి) గోధుమ రంగు మచ్చలు, చుట్టూ పసుపు రంగు కనిపిస్తోంది.",
        "summary_en": "Concentric target-ring brown lesions with yellowing on older tomato leaves caused by Alternaria solani.",
        "symptoms_te": [
            "మొదట కింది పాత ఆకులపై గోధుమ-నలుపు వలయాల మచ్చలు ఏర్పడతాయి.",
            "మచ్చల చుట్టూ ఆకు పసుపు రంగులోకి మారి రాలిపోతుంది.",
        ],
        "symptoms_en": [
            "Dark brown lesions with concentric rings ('bulls-eye' pattern) on older leaves.",
            "Progressive chlorosis around lesions leading to defoliation.",
        ],
        "treatment_organic_te": [
            "ట్రైకోడెర్మా విరిడి @ 5 గ్రా/లీటర్ లేదా వేప కషాయం 5% పిచికారీ చేయండి.",
            "రోగగ్రస్తమైన కింది ఆకులను కత్తిరించి పొలం బయట కాల్చివేయండి.",
        ],
        "treatment_chemical_te": [
            "క్లోరోథలోనిల్ @ 2 గ్రా/లీటర్ లేదా మాంకోజెబ్ @ 2.5 గ్రా/లీటర్ నీటికి కలిపి చల్లండి.",
            "తెగులు ఉధృతి ఉంటే అజోక్సిస్ట్రోబిన్ @ 1 మి.లీ/లీటర్ వాడండి.",
        ],
        "treatment_en": [
            "Prune infected lower leaves and spray Mancozeb 2.5 g/L or Chlorothalonil 2 g/L.",
        ],
        "prevention_te": [
            "పంట మార్పిడి (Crop rotation) పాటించండి; కనీసం 2 ఏళ్లు ఒకే చోట టమాటా/బంగాళాదుంప వేయకండి.",
            "నేల తడి ఆకులపై పడకుండా మల్చింగ్ మరియు డ్రిప్ ఇరిగేషన్ వాడండి.",
        ],
        "prevention_en": [
            "Practice 2-3 year crop rotation away from Solanaceae crops.",
            "Use drip irrigation and plastic/straw mulch to prevent soil splash.",
        ],
        "rag_sources": ["IIHR Tomato Integrated Pest Management Guide"],
    },
    "tomato_late_blight": {
        "disease_id": "tomato_late_blight",
        "crop_en": "Tomato",
        "crop_te": "టమాటా (Tomato)",
        "disease_en": "Tomato Late Blight",
        "disease_te": "టమాటా మలి ఆకుమాడు తెగులు (Late Blight)",
        "is_healthy": False,
        "severity": "Critical",
        "severity_te": "అత్యంత తీవ్రం",
        "visual_signature": {
            "lesion_hue": "water_soaked_dark",
            "yellow_halo": 0.25,
            "brown_spots": 0.90,
            "white_powdery": 0.35,
            "green_ratio": 0.32,
        },
        "summary_te": "చల్లని, తడి వాతావరణంలో వేగంగా వ్యాపించే ఆకుమాడు తెగులు. ఆకులపై నీరు కారుతున్నట్లుగా ముదురు మచ్చలు, వెనుక భాగంలో తెల్లని బూజు కనిపిస్తాయి.",
        "summary_en": "Rapidly spreading water-soaked dark lesions with white downy mold underneath, caused by Phytophthora infestans.",
        "symptoms_te": [
            "ఆకుల అంచుల్లో నీరు పట్టినట్లుగా ఆకుపచ్చ-నలుపు మచ్చలు.",
            "ఉదయం పూట ఆకు కింద భాగంలో తెల్లని బూజు పొర కనిపిస్తుంది.",
            "2-3 రోజుల్లోనే మొక్క మొత్తం నల్లబడి కుళ్లిపోవచ్చు.",
        ],
        "symptoms_en": [
            "Irregular water-soaked greenish-black lesions expanding rapidly.",
            "White cottony fungal-like growth on leaf undersides during high humidity.",
        ],
        "treatment_organic_te": [
            "బోర్డియక్స్ మిశ్రమం (Bordeaux mixture 1%) లేదా కాపర్ ఆక్సీక్లోరైడ్ @ 3 గ్రా/లీటర్ తక్షణమే చల్లండి.",
        ],
        "treatment_chemical_te": [
            "మెటలాక్సిల్ + మాంకోజెబ్ (Ridomil Gold) @ 2 గ్రా/లీటర్ లేదా సైమోక్సానిల్ + మాంకోజెబ్ @ 2.5 గ్రా/లీటర్ వెంటనే పిచికారీ చేయండి.",
        ],
        "treatment_en": [
            "Immediately spray Metalaxyl + Mancozeb (2 g/L) or Cymoxanil + Mancozeb (2.5 g/L).",
        ],
        "prevention_te": [
            "సాయంత్రం వేళల్లో పైనుండి నీరు పోయకండి.",
            "వర్షాకాలంలో ముందస్తుగా రాగి శిలీంధ్రనాశని (Copper Oxychloride) రక్షణ పిచికారీ చేయండి.",
        ],
        "prevention_en": [
            "Avoid overhead watering in evenings and ensure good airflow between plants.",
        ],
        "rag_sources": ["PlantVillage & ICAR Solanaceous Blight Advisory"],
    },
    "tomato_leaf_curl": {
        "disease_id": "tomato_leaf_curl",
        "crop_en": "Tomato",
        "crop_te": "టమాటా (Tomato)",
        "disease_en": "Tomato Yellow Leaf Curl Virus",
        "disease_te": "టమాటా ఆకుముడత వైరస్ (Leaf Curl)",
        "is_healthy": False,
        "severity": "High",
        "severity_te": "ఎక్కువ",
        "visual_signature": {
            "lesion_hue": "yellow_chlorosis_curl",
            "yellow_halo": 0.90,
            "brown_spots": 0.15,
            "white_powdery": 0.10,
            "green_ratio": 0.42,
        },
        "summary_te": "తెల్లదోమ ద్వారా వ్యాపించే వైరస్ తెగులు. ఆకులు పైకి ముడుచుకుని, అంచులు పసుపు రంగులోకి మారుతాయి.",
        "summary_en": "Viral infection vectored by whiteflies (Bemisia tabaci), causing upward leaf curling, yellowing, and stunted growth.",
        "symptoms_te": [
            "కొత్త ఆకులు చిన్నవిగా ఉండి దోనెలాగా పైకి ముడుచుకుంటాయి.",
            "ఆకుల అంచులు పసుపు రంగులోకి మారి మొక్క పెరుగుదల ఆగిపోతుంది.",
        ],
        "symptoms_en": [
            "Upward cupping/curling of young leaves with interveinal yellowing.",
            "Stunted plant canopy and flower drop.",
        ],
        "treatment_organic_te": [
            "తెల్లదోమను అరికట్టడానికి ఎకరానికి 10-12 పసుపు రంగు జిగురు అట్టలు (Yellow Sticky Traps) పెట్టండి.",
            "వేప నూనె (Azadirachtin 1500 ppm) @ 3 మి.లీ/లీటర్ నీటికి కలిపి పిచికారీ చేయండి.",
        ],
        "treatment_chemical_te": [
            "వైరస్ కు మందు లేదు; తెల్లదోమ నివారణకు ఇమిడాక్లోప్రిడ్ @ 0.5 మి.లీ/లీటర్ లేదా థయోమెథాక్సామ్ @ 0.4 గ్రా/లీటర్ చల్లండి.",
            "బాగా వైరస్ సోకిన మొక్కలను వెంటనే పీకి నాశనం చేయండి.",
        ],
        "treatment_en": [
            "Remove infected plants early; control whitefly vectors with Yellow Sticky Traps, Neem oil, or Imidacloprid 0.5 mL/L.",
        ],
        "prevention_te": [
            "నారుమడిని 40-మెష్ నైలాన్ వలతో కప్పి పెంచండి.",
            "పొలం చుట్టూ మొక్కజొన్న లేదా జొన్న సరిహద్దు పంటగా వేయండి.",
        ],
        "prevention_en": [
            "Raise seedlings under 40-mesh insect-proof net and use border crops.",
        ],
        "rag_sources": ["Andhra Pradesh Horticulture Advisory - Tomato"],
    },
    "chilli_powdery_mildew": {
        "disease_id": "chilli_powdery_mildew",
        "crop_en": "Chilli",
        "crop_te": "మిరప (Chilli)",
        "disease_en": "Chilli Powdery Mildew",
        "disease_te": "మిరప బూడిద తెగులు (Powdery Mildew)",
        "is_healthy": False,
        "severity": "Moderate",
        "severity_te": "మధ్యస్థం",
        "visual_signature": {
            "lesion_hue": "white_powdery_patches",
            "yellow_halo": 0.45,
            "brown_spots": 0.15,
            "white_powdery": 0.90,
            "green_ratio": 0.55,
        },
        "summary_te": "మిరప ఆకులపై తెల్లని బూడిద చల్లినట్లుగా పొర కనిపిస్తోంది. ఇది లేవీలులా టౌరికా అనే శిలీంధ్రం వల్ల వస్తుంది.",
        "summary_en": "White talcum-like powdery fungal patches on chilli leaves caused by Leveillula taurica, causing premature leaf drop.",
        "symptoms_te": [
            "ఆకుల పైభాగంలో పసుపు మచ్చలు, కింది భాగంలో తెల్లని బూడిద పొడి కనిపిస్తుంది.",
            "ఆకులు పసుపు రంగుకు మారి కింద రాలిపోతాయి.",
        ],
        "symptoms_en": [
            "Yellowish blotches on upper surface and white powdery growth on lower leaf surface.",
            "Severe defoliation reducing fruit size and sunscald risk.",
        ],
        "treatment_organic_te": [
            "నీటిలో కరిగే గంధకం (Wettable Sulphur 80% WP) @ 3 గ్రా/లీటర్ నీటికి కలిపి చల్లండి (మధ్యాహ్నం ఎండలో వద్దు).",
        ],
        "treatment_chemical_te": [
            "హెక్సాకోనజోల్ @ 2 మి.లీ/లీటర్ లేదా మైక్లోబుటానిల్ @ 1 గ్రా/లీటర్ నీటికి కలిపి పిచికారీ చేయండి.",
        ],
        "treatment_en": [
            "Spray Wettable Sulphur 3 g/L or Hexaconazole 2 mL/L during cool hours.",
        ],
        "prevention_te": [
            "పొలంలో గాలి వెలుతురు బాగా ఉండేలా మొక్కల మధ్య సరైన దూరం పాటించండి.",
            "పసుపు రంగుకు మారిన రాలిన ఆకులను సేకరించి నాశనం చేయండి.",
        ],
        "prevention_en": [
            "Maintain recommended spacing and remove fallen infected leaves.",
        ],
        "rag_sources": ["Guntur Chilli Research Station Advisory (LAM)"],
    },
    "chilli_leaf_curl": {
        "disease_id": "chilli_leaf_curl",
        "crop_en": "Chilli",
        "crop_te": "మిరప (Chilli)",
        "disease_en": "Chilli Murda / Thrips & Mite Curl",
        "disease_te": "మిరప ముడత / నల్లి తెగులు",
        "is_healthy": False,
        "severity": "High",
        "severity_te": "ఎక్కువ",
        "visual_signature": {
            "lesion_hue": "yellow_curl_edge_burn",
            "yellow_halo": 0.78,
            "brown_spots": 0.40,
            "white_powdery": 0.15,
            "green_ratio": 0.46,
        },
        "summary_te": "మిరపలో తామరపురుగులు (పై ముడత) లేదా నల్లి (కింది ముడత) మరియు వైరస్ వల్ల ఆకులు ముడుచుకుపోతున్నాయి.",
        "summary_en": "Leaf curling caused by thrips (upward curl), yellow mites (downward curl), or begomovirus.",
        "symptoms_te": [
            "తామరపురుగుల వల్ల ఆకులు పడవలా పైకి ముడుచుకుని కాడలు పొడుగ్గా అవుతాయి.",
            "నల్లి వల్ల ఆకులు కిందికి ముడుచుకుని గోధుమ రంగుకు మారతాయి.",
        ],
        "symptoms_en": [
            "Upward boat-like curling (thrips) or downward curling with bronzing (mites).",
        ],
        "treatment_organic_te": [
            "నీలి మరియు పసుపు జిగురు అట్టలు ఎకరానికి 10 చొప్పున అమర్చండి; వేప నూనె 5 ml/L పిచికారీ చేయండి.",
        ],
        "treatment_chemical_te": [
            "తామరపురుగులకు స్పైనోశాడ్ @ 0.3 మి.లీ/లీటర్ లేదా ఫిప్రోనిల్ @ 2 మి.లీ/లీటర్ చల్లండి.",
            "నల్లి (Mites) నివారణకు స్పైరోమెసిఫెన్ @ 1 మి.లీ/లీటర్ వాడండి.",
        ],
        "treatment_en": [
            "Use Spinosad 0.3 mL/L or Fipronil 2 mL/L for thrips; Spiromesifen 1 mL/L for mites.",
        ],
        "prevention_te": [
            "నారు నాటే ముందు ఇమిడాక్లోప్రిడ్ ద్రావణంలో వేర్లు ముంచి నాటండి.",
            "అధిక నత్రజని వాడకం తగ్గించండి.",
        ],
        "prevention_en": [
            "Dip seedling roots before transplanting and avoid excess nitrogen.",
        ],
        "rag_sources": ["LAM Farm Guntur Chilli Advisory"],
    },
    "cotton_bacterial_blight": {
        "disease_id": "cotton_bacterial_blight",
        "crop_en": "Cotton",
        "crop_te": "ప్రత్తి (Cotton)",
        "disease_en": "Cotton Bacterial Blight (Angular Leaf Spot)",
        "disease_te": "ప్రత్తి కోణీయ ఆకుమచ్చ / నల్లకాడ తెగులు",
        "is_healthy": False,
        "severity": "Moderate",
        "severity_te": "మధ్యస్థం",
        "visual_signature": {
            "lesion_hue": "angular_dark_brown",
            "yellow_halo": 0.40,
            "brown_spots": 0.78,
            "white_powdery": 0.08,
            "green_ratio": 0.50,
        },
        "summary_te": "ప్రత్తి ఆకులపై ఈనెల మధ్య కోణాకారపు నీటి మచ్చలు నల్లగా మారుతున్నాయి. ఇది బ్యాక్టీరియా వల్ల వచ్చే తెగులు.",
        "summary_en": "Angular water-soaked dark brown spots bounded by leaf veins caused by Xanthomonas citri pv. malvacearum.",
        "symptoms_te": [
            "ఆకులపై కోణాల ఆకారంలో ముదురు ఆకుపచ్చ-గోధుమ మచ్చలు.",
            "తెగులు కాడలకు వ్యాపిస్తే కాడ నల్లబడి విరిగిపోతుంది (Black arm).",
        ],
        "symptoms_en": [
            "Angular dark lesions restricted by veins; blackening of stems (black arm) and boll rot.",
        ],
        "treatment_organic_te": [
            "పసుపు పొడి + బూడిద లేదా సూడోమోనాస్ @ 10 గ్రా/లీటర్ పిచికారీ చేయండి.",
        ],
        "treatment_chemical_te": [
            "కాపర్ ఆక్సీక్లోరైడ్ @ 3 గ్రా/లీటర్ + స్ట్రెప్టోసైక్లిన్ @ 0.1 గ్రా/లీటర్ నీటికి కలిపి చల్లండి.",
        ],
        "treatment_en": [
            "Spray Copper Oxychloride 3 g/L mixed with Streptocycline 0.1 g/L.",
        ],
        "prevention_te": [
            "ఆమ్ల విత్తన శుద్ధి చేసిన విత్తనాలు వాడండి.",
            "పంట కోత తర్వాత పాత ప్రత్తి కొమ్మలను పొలంలో ఉంచకుండా నాశనం చేయండి.",
        ],
        "prevention_en": [
            "Use acid-delinted treated seeds and destroy crop residues after harvest.",
        ],
        "rag_sources": ["CICR Nagpur Cotton Protection Advisory"],
    },
    "potato_early_blight": {
        "disease_id": "potato_early_blight",
        "crop_en": "Potato",
        "crop_te": "బంగాళాదుంప (Potato)",
        "disease_en": "Potato Early Blight",
        "disease_te": "బంగాళాదుంప తొలి ఆకుమాడు తెగులు",
        "is_healthy": False,
        "severity": "Moderate",
        "severity_te": "మధ్యస్థం",
        "visual_signature": {
            "lesion_hue": "brown_concentric",
            "yellow_halo": 0.65,
            "brown_spots": 0.82,
            "white_powdery": 0.05,
            "green_ratio": 0.48,
        },
        "summary_te": "బంగాళాదుంప ఆకులపై వలయాకారపు గోధుమ మచ్చలు మరియు ఆకుల పసుపు రంగు కనిపిస్తోంది.",
        "summary_en": "Dark brown concentric lesions with chlorotic borders on potato foliage caused by Alternaria solani.",
        "symptoms_te": [
            "ఆకులపై గోధుమ రంగు వలయాకారపు మచ్చలు.",
            "మొక్క బలహీనపడి దుంపల పరిమాణం తగ్గుతుంది.",
        ],
        "symptoms_en": [
            "Target-shaped dark necrotic spots with surrounding yellowing.",
        ],
        "treatment_organic_te": [
            "ట్రైకోడెర్మా మరియు వేప నూనె 3 ml/L పిచికారీ చేయండి.",
        ],
        "treatment_chemical_te": [
            "మాంకోజెబ్ @ 2.5 గ్రా/లీటర్ లేదా అజోక్సిస్ట్రోబిన్ @ 1 మి.లీ/లీటర్ నీటికి కలిపి చల్లండి.",
        ],
        "treatment_en": [
            "Spray Mancozeb 2.5 g/L or Azoxystrobin 1 mL/L at 10-day intervals.",
        ],
        "prevention_te": [
            "సమతుల్య పొటాష్ మరియు నత్రజని ఎరువులు వాడండి; ఆరోగ్యకరమైన విత్తన దుంపలు నాటండి.",
        ],
        "prevention_en": [
            "Plant disease-free seed tubers and maintain adequate potassium.",
        ],
        "rag_sources": ["CPRI Shimla Potato Blight Guidelines"],
    },
    "maize_northern_leaf_blight": {
        "disease_id": "maize_northern_leaf_blight",
        "crop_en": "Maize (Corn)",
        "crop_te": "మొక్కజొన్న (Maize)",
        "disease_en": "Maize Northern Corn Leaf Blight",
        "disease_te": "మొక్కజొన్న టర్సికం ఆకుమాడు తెగులు",
        "is_healthy": False,
        "severity": "Moderate",
        "severity_te": "మధ్యస్థం",
        "visual_signature": {
            "lesion_hue": "cigar_gray_tan",
            "yellow_halo": 0.30,
            "brown_spots": 0.72,
            "white_powdery": 0.12,
            "green_ratio": 0.52,
        },
        "summary_te": "మొక్కజొన్న ఆకులపై పొడవాటి సిగార్ ఆకారంలో బూడిద-గోధుమ రంగు మచ్చలు కనిపిస్తున్నాయి.",
        "summary_en": "Long elliptical cigar-shaped grayish-tan lesions on maize leaves caused by Exserohilum turcicum.",
        "symptoms_te": [
            "ఆకులపై 2 నుండి 10 సెం.మీ పొడవుండే పడవ/సిగార్ ఆకారపు బూడిద మచ్చలు.",
            "దిగువ ఆకుల నుండి పైకి వ్యాపిస్తూ కండె పూత దశలో దిగుబడి తగ్గిస్తుంది.",
        ],
        "symptoms_en": [
            "Cigar-shaped gray-green to tan lesions parallel to leaf margins.",
        ],
        "treatment_organic_te": [
            "ప్రారంభ దశలో సూడోమోనాస్ @ 10 గ్రా/లీటర్ పిచికారీ చేయండి.",
        ],
        "treatment_chemical_te": [
            "మాంకోజెబ్ @ 2.5 గ్రా/లీటర్ లేదా ప్రాపికోనజోల్ @ 1 మి.లీ/లీటర్ నీటికి కలిపి చల్లండి.",
        ],
        "treatment_en": [
            "Spray Mancozeb 2.5 g/L or Propiconazole 1 mL/L if disease reaches upper canopy before silking.",
        ],
        "prevention_te": [
            "తెగులు తట్టుకునే హైబ్రిడ్ రకాలను ఎంచుకోండి; పంట మార్పిడి చేయండి.",
        ],
        "prevention_en": [
            "Choose resistant maize hybrids and rotate with legumes.",
        ],
        "rag_sources": ["IIMR Maize Disease Field Guide"],
    },
    "healthy_rice": {
        "disease_id": "healthy_rice",
        "crop_en": "Rice (Paddy)",
        "crop_te": "వరి (Rice)",
        "disease_en": "Healthy Leaf",
        "disease_te": "ఆరోగ్యకరమైన ఆకు (Healthy)",
        "is_healthy": True,
        "severity": "None",
        "severity_te": "ఆరోగ్యంగా ఉంది",
        "visual_signature": {
            "lesion_hue": "uniform_green",
            "yellow_halo": 0.05,
            "brown_spots": 0.05,
            "white_powdery": 0.02,
            "green_ratio": 0.90,
        },
        "summary_te": "మీ పంట ఆకు ఆరోగ్యంగా ఆకుపచ్చ రంగులో ఉంది! ఎటువంటి ప్రధాన తెగులు లక్షణాలు కనిపించలేదు.",
        "summary_en": "The leaf appears healthy with uniform green chlorophyll and no significant necrotic or chlorotic lesions.",
        "symptoms_te": [
            "ఆకు అంతా సమానమైన ఆకుపచ్చ రంగులో ఉంది.",
            "మచ్చలు, బూజు లేదా ముడత లక్షణాలు లేవు.",
        ],
        "symptoms_en": [
            "Uniform healthy green lamina without lesions or chlorosis.",
        ],
        "treatment_organic_te": [
            "ఎటువంటి మందులు అవసరం లేదు. పది రోజులకోసారి వేప నూనె ముందుజాగ్రత్త పిచికారీ సరిపోతుంది.",
        ],
        "treatment_chemical_te": [
            "రసాయన మందులు అవసరం లేదు (అనవసర పిచికారీ ఖర్చు తగ్గించండి).",
        ],
        "treatment_en": [
            "No treatment required. Continue regular field scouting and balanced irrigation.",
        ],
        "prevention_te": [
            "వారానికి ఒకసారి పొలాన్ని పరిశీలిస్తూ ఉండండి.",
            "సమతుల్య ఎరువులు మరియు సరైన నీటి యాజమాన్యం పాటించండి.",
        ],
        "prevention_en": [
            "Continue weekly scouting and balanced nutrient management.",
        ],
        "rag_sources": ["KisanMitra Healthy Crop Checklist"],
    },
    "healthy_tomato": {
        "disease_id": "healthy_tomato",
        "crop_en": "Tomato",
        "crop_te": "టమాటా (Tomato)",
        "disease_en": "Healthy Leaf",
        "disease_te": "ఆరోగ్యకరమైన ఆకు (Healthy)",
        "is_healthy": True,
        "severity": "None",
        "severity_te": "ఆరోగ్యంగా ఉంది",
        "visual_signature": {
            "lesion_hue": "uniform_green",
            "yellow_halo": 0.05,
            "brown_spots": 0.05,
            "white_powdery": 0.02,
            "green_ratio": 0.92,
        },
        "summary_te": "టమాటా ఆకు పూర్తిగా ఆరోగ్యంగా ఉంది. ఎటువంటి ఆకుమాడు లేదా వైరస్ లక్షణాలు లేవు.",
        "summary_en": "Healthy tomato foliage with strong green color and no blight or curl symptoms.",
        "symptoms_te": ["ఆకుపచ్చని ఆరోగ్యకరమైన ఆకు."],
        "symptoms_en": ["Healthy green foliage without lesions."],
        "treatment_organic_te": ["మందుల అవసరం లేదు. ప్రతి 15 రోజులకు వేప నూనె 3 ml/L రక్షణగా చల్లవచ్చు."],
        "treatment_chemical_te": ["రసాయన పిచికారీ అవసరం లేదు."],
        "treatment_en": ["No chemical spray needed."],
        "prevention_te": ["మల్చింగ్ మరియు డ్రిప్ నీటి పద్ధతి కొనసాగించండి."],
        "prevention_en": ["Maintain mulch and drip irrigation schedule."],
        "rag_sources": ["KisanMitra Healthy Crop Checklist"],
    },
}


def list_catalog_summary() -> List[dict]:
    """Return lightweight metadata for UI dropdowns and offline sync."""
    return [
        {
            "disease_id": item["disease_id"],
            "crop_en": item["crop_en"],
            "crop_te": item["crop_te"],
            "disease_en": item["disease_en"],
            "disease_te": item["disease_te"],
            "severity": item["severity"],
            "severity_te": item["severity_te"],
            "is_healthy": item["is_healthy"],
            "summary_te": item["summary_te"],
            "treatment_organic_te": item["treatment_organic_te"],
            "treatment_chemical_te": item["treatment_chemical_te"],
            "prevention_te": item["prevention_te"],
        }
        for item in DISEASE_CATALOG.values()
    ]
