rule_sets = {
    "1": {
        "name": "de-DE",
        "rules": [
            (r'\bSuite\b', r'<lang xml:lang="en-US">Suite</lang>'),
            (r'\bCourtesy Card\b', r'<lang xml:lang="en-US">Courtesy Card</lang>'),
            (r'\bWorld of Hyatt\b', r'<lang xml:lang="en-US">World of Hyatt</lang>'),
            (r'\bLifetime\b', r'<lang xml:lang="en-US">Lifetime</lang>'),
            (r'\bGlobalist\b', r'<lang xml:lang="en-US">Globalist</lang>'),
            (r'\bDiscoverist\b', r'<lang xml:lang="en-US">Discoverist</lang>'),
            (r'\bExplorist\b', r'<lang xml:lang="en-US">Explorist</lang>'),
            (r'\bMember\b', r'<lang xml:lang="en-US">Member</lang>'),
            (r'\bVacation Club\b', r'<lang xml:lang="en-US">Vacation Club</lang>'),
            (r'\bHyatt Inclusive Collection\b', r'<lang xml:lang="en-US">Hyatt Inclusive Collection</lang>'),
            (r'\bAlipay\b', r'<lang xml:lang="en-US">Alipay</lang>'),
            (r'\bApple Pay\b', r'<lang xml:lang="en-US">Apple Pay</lang>'),
            (r'\bWeChat Pay\b', r'<lang xml:lang="en-US">WeChat Pay</lang>'),
            (r'(?<!World of )\bHyatt\b(?! Inclusive Collection\b)', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="ˈhaɪət">Hyatt</phoneme></lang>'),  # leaves World of Hyatt / Hyatt Inclusive Collection to their own rules
            (r'\bMilestone\b', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="majlstɔn">Milestone</phoneme></lang>'),
            (r'\bMiraval\b', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="miʁaval">Miraval</phoneme></lang>'),
        ]
    },
    "2": {
        "name": "fr-FR",
        "rules": [
                (r'\bWorld of Hyatt\b', r'<lang xml:lang="en-US">World of Hyatt</lang>'),
                (r'\bLifetime\b', r'<lang xml:lang="en-US">Lifetime</lang>'),
                (r'Globalist', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="glɔbalist">Globalist</phoneme></lang>'),
                (r'Discoverist', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="diskɔvøʁist">Discoverist</phoneme></lang>'),
                (r'Explorist', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="ɛksplɔʁist">Explorist</phoneme></lang>'),
                (r'\bMember\b', r'<lang xml:lang="en-US">Member</lang>'),
                (r'(?<!World of )Hyatt(?! Inclusive Collection)', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="ˈhaɪət">Hyatt</phoneme></lang>'),  # leaves World of Hyatt / Hyatt Inclusive Collection to their own rules
                (r'\bVacation Club\b', r'<lang xml:lang="en-US">Vacation Club</lang>'),
                (r'Milestone', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="majlstɔn">Milestone</phoneme></lang>'),
                (r'Miraval', r'<lang xml:lang="en-US"><phoneme alphabet="ipa" ph="miʁaval">Miraval</phoneme></lang>'),
                (r'\bHyatt Inclusive Collection\b', r'<lang xml:lang="en-US">Hyatt Inclusive Collection</lang>'),
                (r'\bAlipay\b', r'<lang xml:lang="en-US">Alipay</lang>'),
                (r'\bApple Pay\b', r'<lang xml:lang="en-US">Apple Pay</lang>'),
                (r'\bWeChat Pay\b', r'<lang xml:lang="en-US">WeChat Pay</lang>'),
                (r'\bCourtesy Card\b', r'<lang xml:lang="en-US">Courtesy Card</lang>'),
                (r'\bclientes\b', r'<phoneme alphabet="ipa" ph="kli.jɑ̃t">clientes</phoneme>'),
                (r"\bQu['’]allez-vous\b", r'<phoneme alphabet="ipa" ph="kalevu">Qu’allez-vous</phoneme>'),
                (r'\bDevon\b', r'<phoneme alphabet="ipa" ph="devɔn">Devon</phoneme>'),
                (r"\b(en\s+savoir\s+)(plus)\b(?!\s+(?:long|tôt|tard|vite|rien|jamais|[^\W\d_]+ment)\b)(?![^<>]*(?:>|</(?:phoneme|sub|say-as)>))", r'\1<phoneme alphabet="ipa" ph="ˈplys">\2</phoneme>'),  # "en savoir plus" (learn more): s sounded; not before long/tôt/vite/-ment adverbs or rien ("n’en savoir plus rien")
                (r"(?<!\bplus\s)(?<!\bplus\s\s)\b((?:en|de)\s+)(plus)\b(?=\s*(?:[,;:!?)»”]|\.(?!\.)|</))(?![^<>]*(?:>|</(?:phoneme|sub|say-as)>))", r'\1<phoneme alphabet="ipa" ph="ˈplys">\2</phoneme>'),  # "en plus" / "de plus" at the end of a phrase (En plus, … / une nuit de plus.); not before "…" or a dash ("Rien de plus… simple"); skips "de plus en plus"
                (r"\b((?:\d+(?:[\s.,]\d+)*|deux|trois|quatre|cinq|six|sept|huit|dix|onze|douze|quinze|vingt|trente|quarante|cinquante|soixante|cent|mille|neuf(?=\s+(?!(?:ou|et)\b)[^\W\d_]))(?:\s?(?:%|€|\$)|\s+[^\W\d_]+)?\s+(?:ou|et)\s+)(plus)\b(?=\s*(?:[,;:!)»”]|\.(?!\.)|</))(?![^<>]*(?:>|</(?:phoneme|sub|say-as)>))", r'\1<phoneme alphabet="ipa" ph="ˈplys">\2</phoneme>'),  # "3 nuits ou plus", "18 ans et plus" (or more) at the end of a phrase; needs a number, so "pas ou plus" / "encore un bébé ou plus" (or no longer) are left alone
                (r"(?<!\bplus\s)(?<!\bplus\s\s)\b((?:en|de)\s+)(plus)\b(?=\s+d(?:es?\b|u\b|['’](?!une?\b)))(?![^<>]*(?:>|</(?:phoneme|sub|say-as)>))", r'\1<phoneme alphabet="ipa" ph="ˈplys">\2</phoneme>'),  # en plus de/des/du/d’ (in addition to), de plus de; not "plus d’un/d’une" (more than one) or et/ou plus de ("et plus de stress" can mean "no more stress")
                (r"(?:(?:(?<=[.!?…]\s)|(?<=[.!?…]\s\s))(?<!\b(?-i:[A-Z])\.\s)(?<!\bMM\.\s)(?<!\bDr\.\s)(?<!\bSt\.\s)(?<!\bMme\.\s)(?<!\bMlle\.\s)(?=(?:[«\x22“(–—-]\s*)?(?-i:[A-ZÀ-ÖØ-Þ]))|(?<=:\s)|(?<=:\s\s)|(?:(?<=\x22>)|(?<=/>)|^)(?=\s*(?:[«\x22“(–—-]\s*)?(?-i:[A-ZÀ-ÖØ-Þ])))((?:(?!\b(?:pas|jamais|rien|personne|aucune?|nul(?:le)?|ni|aucunement|nullement)\b|\b(?:moins|sans|avant|peur|crainte|évit\w*|crai\w*|redout\w*|empêch\w*|appréhend\w*)\b(?:[\s,]+[^\W\d_]+){0,3}[\s,]+qu|\bsi\s+ce\s+n)[^.!?;:<>…])*?(?<![\w'’-])(?:ne\s+|n['’])(?-i:(?=[a-zà-öø-ÿœ]|[A-ZÀ-ÖØ-Þ]{2}))(?:(?:me|te|se|nous|vous|le|la|les|lui|leur|y|en)\s+|[mtsl]['’]){0,3}(?!(?:pas|jamais|rien|personne|gu[eè]re|point|que|plus)\b)[^\W\d_]+\s+)(plus)\b(?=\s*(?:[,.;:!?…»”)–—]|</|<break\b)|\s+(?:et\b|(?![aeiouyhàáâäæèéêëìíîïòóôöùúûüÿœ])[^\W\d_]))(?![^<>]*(?:>|</(?:phoneme|sub|say-as)>))", r'\1<phoneme alphabet="ipa" ph="ˈply">\2</phoneme>'),  # negation: ne/n’ + object pronouns + ONE verb + plus, before a consonant, "et" or punctuation (N’attendez plus, Il n’y a plus de, Je n’en veux plus); only from a real sentence start, and not when pas/jamais/rien/personne/aucun/nul/ni, "si ce n’est" or an expletive-ne trigger (avant que, sans que, à moins que, de peur que, éviter que, craindre que …) comes first
                (r"(?<![\w'’-])(?<!\bsi\sce\s)((?:ne\s+|n['’])(?-i:(?=[a-zà-öø-ÿœ]|[A-ZÀ-ÖØ-Þ]{2}))(?:(?:me|te|se|nous|vous|le|la|les|lui|leur|y|en)\s+|[mtsl]['’]){0,3}(?:est|sont|sera|seront|serait|seraient|était|étaient|suis|es|sommes|êtes|serez|serons|seras|serai|serais)\s+)(plus)\b(?=\s*(?:[,.;:!?…»”)–—]|</|<break\b)|\s+(?:et\b|(?![aeiouyhàáâäæèéêëìíîïòóôöùúûüÿœ])[^\W\d_]))(?![^<>]*(?:>|</(?:phoneme|sub|say-as)>))", r'\1<phoneme alphabet="ipa" ph="ˈply">\2</phoneme>'),  # n’est / ne sont / ne sera … plus + consonant: /ply/ whatever the subject (Cette offre n’est plus valable, Rien n’est plus simple); not "si ce n’est plus" (if not more) or the subjunctive "ne soit plus" (expletive ne)
                (r"(?<![\w'’-])((?:ne|non)\s+)(plus)\b(?=\s*(?:[,.;:!?…»”)–—]|</|<break\b)|\s+(?:et\b|(?![aeiouyhàáâäæèéêëìíîïòóôöùúûüÿœ])[^\W\d_]))(?![^<>]*(?:>|</(?:phoneme|sub|say-as)>))", r'\1<phoneme alphabet="ipa" ph="ˈply">\2</phoneme>'),  # "ne plus" + infinitive (pour ne plus perdre de temps), "non plus" (moi non plus)
                (r"(?:(?<=[.!?…:,;(«\x22“–—]\s)|(?<=[.!?…:,;(«\x22“–—]\s\s)|(?<=[(«\x22“])|(?<=\bet\s)|(?<=\bmais\s)|(?<=\bou\s)|(?<=\x22>)|(?<=\x22>\s)|(?<=\x22>\s\s)|(?<=\x22>\s\s\s))(plus)(?=\s+(?:jamais|rien(?!\s+qu)|personne)\b)(?![^<>]*(?:>|</(?:phoneme|sub|say-as)>))", r'<phoneme alphabet="ipa" ph="ˈply">\1</phoneme>'),  # plus jamais / plus rien / plus personne at the start of a clause or after et/mais/ou (Plus jamais d’attente, …, plus rien à payer); not "un véritable plus jamais vu" or "en plus rien"
        ]
    },
    "3": {
        "name": "ja-JP",
        "rules": [
            (r'(?<![A-Za-z0-9])Avis(?![A-Za-z0-9])', r'<phoneme alphabet="sapi" ph="エイビス">Avis</phoneme>'),  # \b fails next to kana/kanji
        ]
    },
    "4": {
        "name": "zh-CN",
        "rules": [
            (r'(?<![A-Za-z0-9])Hyatt Vacation Club(?![A-Za-z0-9])', r'<lang xml:lang="en-US">Hyatt Vacation Club</lang>'),  # \b fails next to Chinese characters
            (r'(?<![A-Za-z0-9])Miraval(?![A-Za-z0-9])', r'<lang xml:lang="en-US">Miraval</lang>'),
            (r'(?<![A-Za-z0-9])Apple Pay(?![A-Za-z0-9])', r'<lang xml:lang="en-US">Apple Pay</lang>'),
            (r'(?<![A-Za-z0-9])Hyatt Studios(?![A-Za-z0-9])', r'<lang xml:lang="en-US">Hyatt <phoneme alphabet="ipa" ph="ˈstjuːdioʊs">Studios</phoneme></lang>'),
        ]
    },
}
