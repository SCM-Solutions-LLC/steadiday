/* ============================================================
   STEADIDAY ASSISTANT
   Answers questions about the app by searching a knowledge base
   compiled into this file. There is no backend and no API key:
   steadiday.com is a static site, so a key shipped to the
   browser would be a key anyone could spend. Every answer below
   is lifted from a real page, and every card links to it.

   Scope is deliberately the product only — plans, features,
   accounts, privacy, setup. Health questions get handed to the
   blog and to a doctor rather than answered here.

   To add an answer: add an entry to KB. `keys` carries the words
   people actually type (including misspellings and synonyms);
   `q` is the canonical phrasing shown on the card.
   ============================================================ */

(function () {
    'use strict';

    var SUPPORT = 'support@steadiday.com';

    /* ---------- Knowledge base ---------- */

    var KB = [
        {
            q: 'How much does SteadiDay cost?',
            keys: ['premium', 'paid', 'upgrade', 'lifetime', 'one time', 'cancel', 'refund', 'manage subscription', 'cost', 'price', 'pricing', 'how much', 'expensive', 'fee', 'charge', 'money', 'pay', 'dollar', 'plan', 'subscription', 'free'],
            a: 'SteadiDay is free. Every feature in the current version is included, with no card to enter, no subscription and no in-app purchases.',
            link: 'pricing.html',
            linkText: 'See what is included'
        },
        {
            q: 'Is there a limit on medications or contacts?',
            keys: ['free plan', 'free limit', 'free tier', 'how many medication', 'how many reminder', 'limit', 'cap', 'maximum'],
            a: 'There are none to plan around. You can add as many medications, reminders and trusted contacts as you need.',
            link: 'pricing.html',
            linkText: 'See what is included'
        },
        {
            q: 'Why are the safety features free?',
            keys: ['why free', 'free forever', 'catch', 'really free', 'how is it free', 'make money'],
            a: 'Everyone deserves access to emergency safety tools regardless of budget. The SOS button, fall detection, medication reminders and daily check-ins will stay free, and so is every other feature in the current version.',
            link: 'index.html#faq',
            linkText: 'Read the FAQ'
        },
        {
            q: 'Does my parent need to create an account?',
            keys: ['account', 'sign up', 'signup', 'register', 'login', 'log in', 'sign in', 'email required'],
            a: 'No. They enter a first name and pick a 4-digit PIN, and that stays on their phone. There is no email address or password to set up.',
            link: 'index.html#faq',
            linkText: 'Read the FAQ'
        },
        {
            q: 'How does Emergency SOS work?',
            keys: ['sos', 'emergency', '911', 'panic button', 'help button', 'call for help', 'emergency button'],
            a: 'Emergency SOS is one tap on the home screen and it is free. It opens three choices: call 911, text your trusted contacts, or call one of them. The text is written for you, with your location if it is available, and opens in Messages. You have to tap send. It does not go out by itself.',
            link: 'index.html#features',
            linkText: 'See how SOS works'
        },
        {
            q: 'How does fall detection work?',
            keys: ['safety session', 'fall', 'falling', 'fell', 'fall detection', 'falls', 'detect fall', 'tumble', 'alway on', 'always on protection'],
            a: 'Tap Start Safety Session on the home screen and keep SteadiDay open. It watches for hard falls until the session ends, so your parent has to start a new one each time. If it detects a fall, a 30-second countdown starts. If nobody responds, the app tries to text their trusted contacts with their location. It can miss falls, and it is not a substitute for a medical alert service.',
            link: 'fall-detection.html',
            linkText: 'See how fall detection works'
        },
        {
            q: 'Do I need a watch or extra device?',
            keys: ['watch', 'apple watch', 'wearable', 'pendant', 'device', 'hardware', 'extra equipment', 'monitor', 'bracelet'],
            a: 'No extra hardware. SteadiDay runs on your parent’s iPhone and uses the phone’s own sensors for fall detection, so there is nothing to charge, wear or replace.',
            link: 'index.html#features',
            linkText: 'See the features'
        },
        {
            q: 'How do medication reminders work?',
            keys: ['medication', 'medicine', 'meds', 'pill', 'prescription', 'dose', 'reminder', 'remind', 'scan label', 'adherence'],
            a: 'Add medications by scanning the pill bottle or typing the name, set reminder times, and get gentle notifications. Each dose they check off is recorded. There is no missed-dose alert to family.',
            link: 'index.html#features',
            linkText: 'See medication reminders'
        },
        {
            q: 'What is a Care Summary?',
            keys: ['share activity', 'family link', 'caregiver', 'care summary', 'share', 'sharing', 'adult child', 'son', 'daughter', 'check on', 'monitor parent', 'can i see', 'keep an eye', 'see my mom', 'see my dad', 'see my parent', 'see their medication', 'remotely', 'from my phone'],
            a: 'A Care Summary is a message your parent sends you from the app. It lists that day’s check-in, medicines and tasks, and they choose what to include. You do not need the app to read it. It is not a live view, so you only see what they send.',
            link: 'index.html#features',
            linkText: 'See what is in the app'
        },
        {
            q: 'What can I see as a trusted contact?',
            keys: ['trusted contact', 'contact', 'alert', 'notified', 'text message', 'who gets told', 'emergency contact'],
            a: 'If a fall is detected during a Safety Session and your parent doesn’t respond within 30 seconds, the app tries to text you their location. If they use SOS, they can call you, or send you a ready-written text from their Messages app. They can also send you a Care Summary, which is a message listing the day’s check-in, medicines and tasks. Nothing else is shared with you.',
            link: 'index.html#faq',
            linkText: 'Read the FAQ'
        },
        {
            q: 'What if my parent is not good with technology?',
            keys: ['simple mode', 'easy mode', 'large button', 'big button', 'confusing', 'hard to use', 'tech savvy', 'technology', 'difficult', 'complicated', 'learn', 'elderly', 'senior', 'old', 'eyesight', 'help them set up'],
            a: 'SteadiDay uses large buttons and large text, and the SOS button is on the home screen. You can set the whole thing up for them in about five minutes. The one habit to practice together is starting a Safety Session, because fall detection is off until they do.',
            link: 'index.html#how-it-works',
            linkText: 'See the four setup steps'
        },
        {
            q: 'Does it work with Apple Health?',
            keys: ['apple health', 'healthkit', 'health app', 'steps', 'heart rate', 'sleep', 'sync health'],
            a: 'Yes. The Health tab shows today’s steps, heart rate, sleep, exercise and weight from Apple Health. Apple Health data stays on the device.',
            link: 'index.html#features',
            linkText: 'See the health dashboard'
        },
        {
            q: 'Is my parent’s information private?',
            keys: ['privacy', 'private', 'data', 'secure', 'security', 'who can see', 'sell data', 'tracking', 'confidential', 'gdpr', 'hipaa'],
            a: 'Their data is stored on their iPhone and protected by its built-in security. It is shared only when they send it, such as an SOS text or a Care Summary, or when a fall alert goes out. Apple Health data stays on their device.',
            link: 'privacy.html',
            linkText: 'Read the privacy policy'
        },
        {
            q: 'How is my data protected?',
            keys: ['encryption', 'encrypted', 'protect', 'breach', 'hack', 'safe', 'server', 'stored where'],
            a: 'The security policy sets out how data is stored and protected, and there is a published data breach policy covering what happens if something goes wrong. Data retention and deletion are covered in their own policy too.',
            link: 'security.html',
            linkText: 'Read the security policy'
        },
        {
            q: 'How do I delete my data?',
            keys: ['delete', 'delete account', 'remove data', 'erase', 'retention', 'how long kept', 'close account'],
            a: 'The data retention policy explains how long each kind of data is kept and how to have it removed. If you want an account and its data deleted, email ' + SUPPORT + ' and the retention policy covers what happens next.',
            link: 'data-retention.html',
            linkText: 'Read the data retention policy'
        },
        {
            q: 'How long does setup take?',
            keys: ['setup', 'set up', 'install', 'get started', 'how long', 'steps', 'begin', 'first time'],
            a: 'About five minutes, in four steps: download the app and pick a PIN; add the people who should be told if something happens; scan a pill bottle or type the name and choose reminder times; then practice starting a Safety Session, which turns on fall detection while it runs.',
            link: 'index.html#how-it-works',
            linkText: 'See the four steps'
        },
        {
            q: 'Where do I download SteadiDay?',
            keys: ['download', 'app store', 'get the app', 'install', 'iphone', 'ios', 'link to app'],
            a: 'SteadiDay is free on the App Store for iPhone. There is nothing to buy inside the app.',
            link: 'https://apps.apple.com/app/apple-store/id6758526744?pt=128322452&ct=assistant&mt=8',
            linkText: 'Get SteadiDay on the App Store'
        },
        {
            q: 'Is there an Android version?',
            keys: ['android', 'samsung', 'google play', 'play store', 'pixel', 'ipad', 'phone support'],
            a: 'SteadiDay is an iPhone app today — it relies on iPhone sensors and Apple Health. There is no Android version available at the moment. Email ' + SUPPORT + ' if you would like to be told when that changes.',
            link: 'index.html',
            linkText: 'See what SteadiDay does'
        },
        {
            q: 'What are daily check-ins?',
            keys: ['check in', 'checkin', 'daily check', 'im okay', 'okay button', 'wellness check'],
            a: 'A daily check-in is a question on the home screen asking how your parent is feeling. One tap answers it. It stays on their phone unless they include it in a Care Summary they send you.',
            link: 'index.html#features',
            linkText: 'See the features'
        },
        {
            q: 'What else is in the app?',
            keys: ['tools', 'magnifier', 'flashlight', 'notes', 'find my car', 'mind break', 'brain game', 'puzzle', 'food', 'water', 'calendar', 'backup', 'restore', 'what else'],
            a: 'Food and water tracking, Mind Breaks (brain games, word puzzles and calming activities), sync with Apple Calendar and Apple Reminders, ready-made task ideas, doctors’ contact details, and the helpful tools: magnifier, flashlight, notes and Find My Car. All of it is free.',
            link: 'pricing.html',
            linkText: 'See what is included'
        },
        {
            q: 'Who makes SteadiDay?',
            keys: ['who makes', 'company', 'scm solutions', 'about', 'behind the app', 'where based', 'virginia'],
            a: 'SteadiDay is built by SCM Solutions LLC in Virginia, USA.',
            link: 'index.html',
            linkText: 'About SteadiDay'
        },
        {
            q: 'How do I contact support?',
            keys: ['contact', 'support', 'email', 'help', 'talk to someone', 'customer service', 'phone number', 'reach you'],
            a: 'Email ' + SUPPORT + ' and a real person will reply. That is the right route for billing questions, account deletion, bug reports and anything this assistant could not answer.',
            link: 'mailto:' + SUPPORT,
            linkText: 'Email ' + SUPPORT
        }
    ];

    /* Starter questions. Kept to four so the panel opens without
       a wall of options to read. */
    var STARTERS = [
        'How much does it cost?',
        'How does fall detection work?',
        'Is my data private?',
        'Does my parent need an account?'
    ];

    /* Health questions get handed to a doctor, never answered here.
       The terms come in two strengths, because when they are
       checked matters as much as what they are.

       STRONG terms are clinical: nobody types "dosage" or
       "symptoms" wanting to know about the app. These are checked
       BEFORE the product search, because a product entry can win
       a medical question on a shared word — "what dosage of
       aspirin is safe" matched the security entry on "safe" and
       answered with the data-protection policy. A wrong answer
       there is worse than no answer.

       SOFT terms are health topics that are also ordinary words,
       so they are only consulted once the product search has come
       up empty. That keeps "medication reminders" and "exercises
       for balance" answering as features. */
    var HEALTH_STRONG = [
        'symptom', 'symptoms', 'diagnose', 'diagnosis', 'dosage', 'dose', 'doses',
        'side effect', 'side effects', 'drug interaction', 'interactions', 'milligram', 'mg',
        'prescribe', 'prescribed', 'treatment', 'treat', 'cure', 'should i take',
        'safe to take', 'how much should i take', 'is it bad for', 'contraindication'
    ];

    var HEALTH_SOFT = [
        'disease', 'doctor', 'blood pressure', 'cholesterol', 'diabetes', 'dementia',
        'alzheimer', 'arthritis', 'cancer', 'vitamin', 'supplement', 'diet', 'nutrition',
        'vaccine', 'flu', 'covid', 'pain', 'hurt', 'ache', 'dizzy', 'sleep apnea',
        'weight loss', 'stroke', 'heart attack', 'kidney', 'osteoporosis', 'fracture',
        'depression', 'anxiety', 'infection', 'blood test', 'cognitive decline'
    ];

    var STOPWORDS = {
        a: 1, an: 1, and: 1, are: 1, as: 1, at: 1, be: 1, but: 1, by: 1, can: 1, do: 1,
        does: 1, for: 1, from: 1, get: 1, has: 1, have: 1, how: 1, i: 1, if: 1, in: 1,
        is: 1, it: 1, its: 1, me: 1, my: 1, of: 1, on: 1, or: 1, that: 1, the: 1, there: 1,
        this: 1, to: 1, up: 1, was: 1, what: 1, when: 1, where: 1, which: 1, will: 1,
        with: 1, you: 1, your: 1
    };

    /* ---------- Search ---------- */

    function normalise(text) {
        return String(text).toLowerCase().replace(/[^a-z0-9\s]/g, ' ').replace(/\s+/g, ' ').trim();
    }

    /* Enough stemming to tie "falls"/"falling"/"fell" to "fall"
       without pulling in a stemmer library. */
    function stem(word) {
        if (word.length > 5 && /ing$/.test(word)) return word.slice(0, -3);
        if (word.length > 4 && /ed$/.test(word)) return word.slice(0, -2);
        if (word.length > 4 && /ies$/.test(word)) return word.slice(0, -3) + 'y';
        if (word.length > 3 && /es$/.test(word)) return word.slice(0, -2);
        if (word.length > 3 && /s$/.test(word)) return word.slice(0, -1);
        return word;
    }

    function tokenise(text) {
        var words = normalise(text).split(' ');
        var out = [];
        for (var i = 0; i < words.length; i++) {
            var w = words[i];
            if (!w || STOPWORDS[w]) continue;
            out.push(stem(w));
        }
        return out;
    }

    /* Each entry gets its searchable text stemmed once, up front,
       so a keystroke-fast search never re-does the work.

       Single-word keys and the words inside multi-word keys are
       indexed apart, because conflating them ranks badly: every
       word of "how many medication" scored as a full keyword hit,
       which let the plan-limits entry tie with the medication
       entry on the query "medication reminders". A word borrowed
       from a phrase is a weak signal; the phrase itself is a
       strong one. */
    for (var i = 0; i < KB.length; i++) {
        var single = [];
        var fromPhrase = [];
        var phrases = [];
        for (var k = 0; k < KB[i].keys.length; k++) {
            var key = KB[i].keys[k];
            var words = tokenise(key);
            if (key.indexOf(' ') > -1) {
                phrases.push(normalise(key));
                fromPhrase = fromPhrase.concat(words);
            } else {
                single = single.concat(words);
            }
        }
        KB[i]._keys = ' ' + single.join(' ') + ' ';
        KB[i]._phraseWords = ' ' + fromPhrase.join(' ') + ' ';
        KB[i]._phrases = phrases;
        KB[i]._q = ' ' + tokenise(KB[i].q).join(' ') + ' ';
        KB[i]._a = ' ' + tokenise(KB[i].a).join(' ') + ' ';
    }

    function search(query) {
        var raw = normalise(query);
        var tokens = tokenise(query);
        if (!tokens.length) return [];

        var scored = [];
        for (var i = 0; i < KB.length; i++) {
            var entry = KB[i];
            var score = 0;

            /* A typed phrase that matches a key outright is the
               strongest signal there is — "how much" beating a
               scatter of single-word hits elsewhere. */
            for (var k = 0; k < entry._phrases.length; k++) {
                if (raw.indexOf(entry._phrases[k]) > -1) score += 10;
            }

            for (var t = 0; t < tokens.length; t++) {
                var tok = ' ' + tokens[t] + ' ';
                if (entry._keys.indexOf(tok) > -1) score += 6;
                else if (entry._q.indexOf(tok) > -1) score += 3;
                else if (entry._phraseWords.indexOf(tok) > -1) score += 2;
                else if (entry._a.indexOf(tok) > -1) score += 1;
            }

            if (score > 0) scored.push({ entry: entry, score: score / tokens.length });
        }

        scored.sort(function (a, b) { return b.score - a.score; });

        /* Only keep runners-up that are genuinely close to the
           best match, so a confident answer is not buried under
           three weak ones. */
        var out = [];
        for (var s = 0; s < scored.length && out.length < 3; s++) {
            if (scored[s].score < 1.5) continue;
            if (out.length && scored[s].score < scored[0].score * 0.55) break;
            out.push(scored[s].entry);
        }
        return out;
    }

    function matchesAny(query, terms) {
        var raw = normalise(query);
        var padded = ' ' + raw + ' ';
        for (var i = 0; i < terms.length; i++) {
            var term = normalise(terms[i]);
            if (term.indexOf(' ') > -1) {
                if (raw.indexOf(term) > -1) return true;
            } else if (padded.indexOf(' ' + term + ' ') > -1) {
                return true;
            }
        }
        return false;
    }

    /* ---------- Links ---------- */

    /* Knowledge base links are written as if from the site root.
       Blog posts live one level down, so they need the hop. */
    var BASE = /\/blog\//.test(window.location.pathname) ? '../' : '';

    function resolve(href) {
        if (/^(https?:|mailto:)/.test(href)) return href;
        return BASE + href;
    }

    /* ---------- Rendering ---------- */

    var panel, body, input, launcher, liveRegion, lastFocus;

    function el(tag, className, text) {
        var node = document.createElement(tag);
        if (className) node.className = className;
        if (text != null) node.textContent = text;
        return node;
    }

    function resultCard(entry) {
        var card = el('div', 'sd-assistant-result');
        card.appendChild(el('h3', null, entry.q));
        card.appendChild(el('p', null, entry.a));
        var a = el('a', null, entry.linkText);
        a.href = resolve(entry.link);
        // The page's App Store conversion listener only binds links present at load,
        // so links added here report the click themselves. Label matches scripts/inject_gtag.py.
        if (a.href.indexOf('apps.apple.com') !== -1) {
            a.addEventListener('click', function () {
                if (typeof gtag === 'function') {
                    gtag('event', 'conversion', { send_to: 'AW-17929124014/gDbcCLbkio4cEK7xouVC' });
                }
            });
        }
        card.appendChild(a);
        return card;
    }

    function noticeCard(heading, parts) {
        var card = el('div', 'sd-assistant-notice');
        card.appendChild(el('h3', null, heading));
        var p = el('p');
        for (var i = 0; i < parts.length; i++) {
            if (typeof parts[i] === 'string') {
                p.appendChild(document.createTextNode(parts[i]));
            } else {
                var a = el('a', null, parts[i].text);
                a.href = resolve(parts[i].href);
                p.appendChild(a);
            }
        }
        card.appendChild(p);
        return card;
    }

    /* `shown` are the entries already on screen. Offering
       "How much does it cost?" directly underneath the answer to
       that very question reads like the assistant was not
       listening, so those starters are dropped. */
    function starterList(heading, shown) {
        var skip = (shown || []).map(function (entry) { return entry.q; });
        var offer = STARTERS.filter(function (question) {
            var top = search(question)[0];
            return !top || skip.indexOf(top.q) === -1;
        });
        if (!offer.length) return null;

        var wrap = el('div');
        wrap.appendChild(el('p', 'sd-assistant-intro', heading));
        var list = el('ul', 'sd-assistant-chips');
        offer.forEach(function (question) {
            var li = el('li');
            var chip = el('button', 'sd-assistant-chip', question);
            chip.type = 'button';
            chip.addEventListener('click', function () {
                input.value = question;
                answer(question);
            });
            li.appendChild(chip);
            list.appendChild(li);
        });
        wrap.appendChild(list);
        return wrap;
    }

    function showWelcome() {
        body.textContent = '';
        var starters = starterList('Popular questions');
        if (starters) body.appendChild(starters);
    }

    function announce(message) {
        /* Cleared first so a repeated message is still read out. */
        liveRegion.textContent = '';
        window.setTimeout(function () { liveRegion.textContent = message; }, 60);
    }

    function answer(query) {
        /* A clinical question is routed before the search runs, so
           no product card can win it on a shared word. */
        var clinical = matchesAny(query, HEALTH_STRONG);
        var matches = clinical ? [] : search(query);
        body.textContent = '';

        var asked = el('p', 'sd-assistant-asked');
        asked.appendChild(document.createTextNode('You asked: '));
        asked.appendChild(el('strong', null, query));
        body.appendChild(asked);

        if (matches.length) {
            matches.forEach(function (entry) { body.appendChild(resultCard(entry)); });
            announce(matches.length === 1
                ? 'One answer found: ' + matches[0].q
                : matches.length + ' answers found. ' + matches[0].q);
        } else if (clinical || matchesAny(query, HEALTH_SOFT)) {
            body.appendChild(noticeCard('That one is for your doctor', [
                'This assistant only answers questions about the SteadiDay app, so it is the wrong place for health advice — please talk to a doctor or pharmacist about anything medical. Our ',
                { href: 'blog/index.html', text: 'health blog' },
                ' covers topics like this with sources, and it is worth reading alongside professional advice rather than instead of it.'
            ]));
            announce('This assistant answers questions about the app only. Health questions are better for a doctor.');
        } else {
            body.appendChild(noticeCard('No answer for that one', [
                'Nothing in here matched that. Try asking about pricing, Emergency SOS, fall detection, medication reminders, the Care Summary, privacy or setup — or email ',
                { href: 'mailto:' + SUPPORT, text: SUPPORT },
                ' and a real person will reply.'
            ]));
            announce('No answer found for that question.');
        }

        var starters = starterList(matches.length ? 'Also asked' : 'Try one of these', matches);
        if (starters) {
            var more = el('div', 'sd-assistant-more');
            more.appendChild(starters);
            body.appendChild(more);
        }
        body.scrollTop = 0;

        if (typeof window.gtag === 'function') {
            window.gtag('event', 'assistant_query', {
                search_term: query,
                results: matches.length
            });
        }
    }

    /* ---------- Panel wiring ---------- */

    var ICON_ASK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>';
    var ICON_CLOSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>';
    var ICON_SEND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';

    function open() {
        lastFocus = document.activeElement;
        panel.hidden = false;
        launcher.hidden = true;
        launcher.setAttribute('aria-expanded', 'true');
        input.focus();
    }

    function close() {
        panel.hidden = true;
        launcher.hidden = false;
        launcher.setAttribute('aria-expanded', 'false');
        if (lastFocus && typeof lastFocus.focus === 'function') lastFocus.focus();
        else launcher.focus();
    }

    /* Tab stays inside the panel while it is open, so a keyboard
       user cannot wander into the page behind it. */
    function trapTab(event) {
        if (event.key !== 'Tab') return;
        var stops = panel.querySelectorAll('button, input, a[href]');
        if (!stops.length) return;
        var first = stops[0];
        var last = stops[stops.length - 1];
        if (event.shiftKey && document.activeElement === first) {
            event.preventDefault();
            last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
            event.preventDefault();
            first.focus();
        }
    }

    function build() {
        launcher = el('button', 'sd-assistant-launcher');
        launcher.type = 'button';
        launcher.id = 'sd-assistant-launcher';
        launcher.setAttribute('aria-expanded', 'false');
        launcher.setAttribute('aria-controls', 'sd-assistant-panel');
        launcher.innerHTML = ICON_ASK;
        launcher.appendChild(document.createTextNode('Ask a question'));
        launcher.addEventListener('click', open);

        panel = el('div', 'sd-assistant-panel');
        panel.id = 'sd-assistant-panel';
        panel.hidden = true;
        panel.setAttribute('role', 'dialog');
        panel.setAttribute('aria-modal', 'false');
        panel.setAttribute('aria-labelledby', 'sd-assistant-heading');

        var head = el('div', 'sd-assistant-head');
        var title = el('div', 'sd-assistant-title');
        var heading = el('h2', null, 'Ask about SteadiDay');
        heading.id = 'sd-assistant-heading';
        title.appendChild(heading);
        title.appendChild(el('p', null, 'Questions about plans, features, privacy and setup — answered from this site.'));
        head.appendChild(title);

        var closeBtn = el('button', 'sd-assistant-close');
        closeBtn.type = 'button';
        closeBtn.innerHTML = ICON_CLOSE;
        closeBtn.setAttribute('aria-label', 'Close the question panel');
        closeBtn.addEventListener('click', close);
        head.appendChild(closeBtn);
        panel.appendChild(head);

        var form = el('form', 'sd-assistant-form');
        form.setAttribute('role', 'search');
        input = el('input', 'sd-assistant-input');
        input.type = 'search';
        input.id = 'sd-assistant-input';
        input.placeholder = 'Type your question';
        input.setAttribute('aria-label', 'Type your question about SteadiDay');
        input.autocomplete = 'off';
        form.appendChild(input);

        var send = el('button', 'sd-assistant-send');
        send.type = 'submit';
        send.innerHTML = ICON_SEND;
        send.setAttribute('aria-label', 'Find an answer');
        form.appendChild(send);

        form.addEventListener('submit', function (event) {
            event.preventDefault();
            var query = input.value.trim();
            if (query) answer(query);
        });
        panel.appendChild(form);

        body = el('div', 'sd-assistant-body');
        body.id = 'sd-assistant-results';
        panel.appendChild(body);

        liveRegion = el('p', 'sd-assistant-live');
        liveRegion.setAttribute('aria-live', 'polite');
        panel.appendChild(liveRegion);

        panel.addEventListener('keydown', trapTab);
        document.addEventListener('keydown', function (event) {
            if (event.key === 'Escape' && !panel.hidden) close();
        });

        document.body.appendChild(launcher);
        document.body.appendChild(panel);
        showWelcome();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', build);
    } else {
        build();
    }
})();
