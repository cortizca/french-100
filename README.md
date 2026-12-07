# 100 Jours de Français ✍️🇫🇷

**15 minutes a day of French writing and grammar, from B1 to B2.**

Each day has one short writing prompt built around one grammar point. Write 6–8 sentences and use the day's grammar point at least 3 times. Then get your text corrected and log your mistakes. Every 5th day is a review day.

> Format: 20 grammar units × 5 days. Days 1–4 of each unit are writing prompts. Day 5 is a review: rewrite the week's corrected sentences from memory, then write 3 new ones.

## The 15-Minute Routine

| Minutes | Step |
|---|---|
| 0–2 | Read the prompt and the grammar focus. Plan to use the focus at least 3 times. |
| 2–12 | Write 6–8 sentences **without a dictionary**. Mark the words you're unsure of with `(?)`. |
| 12–15 | Look up the marked words. Check gender, agreement and tense yourself. |
| After | Commit. The review bot corrects the entry and logs everything (about 1–2 min). |

## The 100-Day Challenge

1. On GitHub: **Add file → Create new file** → name it `journal/day-001.md` (3 digits).
2. Paste [`TEMPLATE.md`](TEMPLATE.md), set `day` and `date`, write under **Mon texte**, and commit to `main`.
3. Wait a minute or two, then open the file again. The bot adds corrections, a corrected text, vocabulary and a takeaway, and ticks the day below (`⬜` → `✅`).
4. Check [`PROGRESS.md`](PROGRESS.md) for your streak, error trend, weak areas and grammar confidence.
5. Every Monday, an Issue appears with a quiz built from your own recent mistakes. Close it when done.
6. Optional: post your progress with **#100JoursDeFrançais**.

## How the review bot works

```
journal/day-007.md pushed
   └─► .github/workflows/review.yml
         ├─ scripts/find_pending.py    entries with no review yet
         ├─ Claude (claude-code-action) reads prompts/review.md → writes reviews/day-007.json
         ├─ scripts/build.py           validates JSON, renders it into the entry,
         │                             rebuilds data/ + PROGRESS.md, ticks README
         └─ commits back to main
```

| File | What it holds |
|---|---|
| `reviews/day-XXX.json` | Claude's structured review: the source of truth |
| `data/errors.csv` | Every mistake: day, unit, tag, severity, incorrect, correct, why |
| `data/vocab.csv` | Suggested vocabulary, deduplicated |
| `data/topics.json` | Accuracy on each unit's target structure |
| `data/curriculum.json` | The 100 prompts, units and focus points |
| `PROGRESS.md` | Generated dashboard |

To re-review an entry, delete its `reviews/day-XXX.json` and run the workflow from the **Actions** tab. To fix a review by hand, edit the JSON and run the workflow: everything is rebuilt from the JSON.

## Setup (one time)

1. Install the Claude GitHub App on this repo: <https://github.com/apps/claude>.
2. On your Mac, in Terminal, run `claude setup-token` (needs Claude Code installed and a Pro/Max plan). Copy the token it prints.
3. In the repo: **Settings → Secrets and variables → Actions → New repository secret**. Name: `CLAUDE_CODE_OAUTH_TOKEN`, value: the token.
4. **Settings → Actions → General → Workflow permissions**: select **Read and write permissions**.
5. Commit your first entry.


Day 1: Présent + verbes pronominaux. Day 100: Rewrite your Day 1 entry with everything you've learned.

## Progress Tracker

| # | Grammar unit | Days |
|---|---|---|
| 1 | [Présent + verbes pronominaux](#1-présent--verbes-pronominaux) | 1–5 |
| 2 | [Passé composé vs imparfait](#2-passé-composé-vs-imparfait) | 6–10 |
| 3 | [Accord du participe passé](#3-accord-du-participe-passé) | 11–15 |
| 4 | [Futur simple & futur proche](#4-futur-simple--futur-proche) | 16–20 |
| 5 | [Pronoms COD / COI](#5-pronoms-cod--coi) | 21–25 |
| 6 | [Pronoms y et en](#6-pronoms-y-et-en) | 26–30 |
| 7 | [Articles, partitifs, quantités](#7-articles-partitifs-quantités) | 31–35 |
| 8 | [Prépositions](#8-prépositions) | 36–40 |
| 9 | [Comparatif & superlatif](#9-comparatif--superlatif) | 41–45 |
| 10 | [Pronoms relatifs qui, que, où, dont](#10-pronoms-relatifs-qui-que-où-dont) | 46–50 |
| 11 | [Conditionnel présent](#11-conditionnel-présent) | 51–55 |
| 12 | [Hypothèses avec si](#12-hypothèses-avec-si) | 56–60 |
| 13 | [Plus-que-parfait](#13-plus-que-parfait) | 61–65 |
| 14 | [Subjonctif : nécessité, volonté](#14-subjonctif--nécessité-volonté) | 66–70 |
| 15 | [Subjonctif vs indicatif : émotion, doute](#15-subjonctif-vs-indicatif--émotion-doute) | 71–75 |
| 16 | [Cause & conséquence](#16-cause--conséquence) | 76–80 |
| 17 | [Opposition & concession](#17-opposition--concession) | 81–85 |
| 18 | [Discours rapporté](#18-discours-rapporté) | 86–90 |
| 19 | [Voix passive & lequel / auquel / duquel](#19-voix-passive--lequel--auquel--duquel) | 91–95 |
| 20 | [Gérondif & infinitif passé](#20-gérondif--infinitif-passé) | 96–100 |

---

## 1. Présent + verbes pronominaux

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **1** | ⬜ | Décris ta routine du matin un jour de semaine, du réveil jusqu'à ton arrivée au travail. | *Je me réveille vers…* |
| **2** | ⬜ | Décris une journée typique au travail : tes tâches, tes réunions, tes outils. | *D'habitude, je commence par…* |
| **3** | ⬜ | Présente ton quartier à quelqu'un qui va y emménager. | *Dans mon quartier, on trouve…* |
| **4** | ⬜ | Décris ton week-end idéal, heure par heure. | *Le samedi, je me lève…* |
| **5** | ⬜ | **RÉVISION** : réécris de mémoire les phrases corrigées de la semaine, puis 3 nouvelles phrases avec *se lever, s'habiller, se dépêcher*. | |

## 2. Passé composé vs imparfait

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **6** | ⬜ | Raconte ton premier jour dans ton emploi actuel. | *Quand je suis arrivée, il y avait…* |
| **7** | ⬜ | Raconte un souvenir d'enfance. | *Quand j'étais petite, …* |
| **8** | ⬜ | Raconte un défi physique que tu as relevé. | *Il faisait… quand j'ai commencé à…* |
| **9** | ⬜ | Raconte une journée où tout a mal tourné. | *Ce matin-là, il pleuvait et…* |
| **10** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis raconte en 3 phrases ce que tu faisais quand tu as reçu une bonne nouvelle. | |

## 3. Accord du participe passé

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **11** | ⬜ | Qu'est-ce que tu as fait hier soir ? Utilise au moins 3 verbes avec *être* (aller, rentrer, sortir…). | *Hier soir, je suis rentrée…* |
| **12** | ⬜ | Raconte ta journée d'hier avec des verbes pronominaux au passé. | *Je me suis levée à…* |
| **13** | ⬜ | Parle d'une série ou d'un livre récent (COD placé avant le verbe). | *La série que j'ai regardée…* |
| **14** | ⬜ | Raconte un voyage fait avec des amies ou ta famille. | *Nous sommes parties…* |
| **15** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases avec « les … que j'ai … » (accord avec le COD). | |

## 4. Futur simple & futur proche

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **16** | ⬜ | Décris tes projets pour les vacances des fêtes. | *Pendant les fêtes, je vais…* |
| **17** | ⬜ | Imagine ta vie dans cinq ans. | *Dans cinq ans, je serai…* |
| **18** | ⬜ | Écris tes objectifs pour ces 100 jours de français. | *À la fin du défi, je pourrai…* |
| **19** | ⬜ | Prédis comment le travail des analystes de données changera avec l'IA. | *Dans dix ans, les analystes ne feront plus…* |
| **20** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases avec *quand* + futur (« Quand j'aurai le temps, je… »). | |

## 5. Pronoms COD / COI

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **21** | ⬜ | Quels cadeaux offres-tu cette année, et à qui ? | *À ma sœur, je lui offre…* |
| **22** | ⬜ | Décris comment tu gères tes courriels au travail. | *Je les lis le matin et je leur réponds…* |
| **23** | ⬜ | Donne des conseils à un nouveau collègue (impératif + pronoms). | *Les rapports ? Vérifie-les avant de…* |
| **24** | ⬜ | Parle d'une personne que tu admires. | *Je l'admire parce que…* |
| **25** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases au passé composé avec un pronom (« je l'ai vue », « je leur ai écrit »). | |

## 6. Pronoms y et en

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **26** | ⬜ | Parle de tes habitudes au supermarché. | *Du café ? J'en achète…* |
| **27** | ⬜ | Parle d'un endroit où tu vas souvent. | *Le parc ? J'y vais…* |
| **28** | ⬜ | Parle de tes applis et outils préférés : combien en as-tu, lesquels utilises-tu ? | *Des applis de langue, j'en ai…* |
| **29** | ⬜ | Réponds : Tu habites à Toronto depuis quand ? Tu en es contente ? Tu penses à déménager ? | *J'y habite depuis…* |
| **30** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases avec *y* ou *en* à la forme négative (« je n'y vais plus »). | |

## 7. Articles, partitifs, quantités

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **31** | ⬜ | Décris ce que tu manges dans une journée typique. | *Le matin, je prends du…* |
| **32** | ⬜ | Écris ta liste d'épicerie pour un repas de fête, avec des quantités. | *Il me faut un kilo de…, deux boîtes de…* |
| **33** | ⬜ | Explique une recette de ton pays. | *Pour faire ce plat, il faut de la…* |
| **34** | ⬜ | Ce que tu ne manges pas ou ne bois pas (négation + *de*). | *Je ne bois pas de…* |
| **35** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases qui opposent *le / du / de* (« J'aime le thé, je bois du thé, je ne bois pas de café »). | |

## 8. Prépositions

*Lieux, et verbes + à / de.*

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **36** | ⬜ | Parle des pays et des villes que tu as visités ou veux visiter. | *Je suis allée au…, en…, à…* |
| **37** | ⬜ | Décris ton trajet pour aller au travail. | *Je pars de chez moi à…* |
| **38** | ⬜ | Ce que tu as commencé à faire ou arrêté de faire cette année. | *J'ai commencé à…, j'ai décidé de…* |
| **39** | ⬜ | Décris ton coin de travail (sur, sous, à côté de, en face de). | *À gauche de mon écran, il y a…* |
| **40** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases avec *essayer de / réussir à / s'habituer à*. | |

## 9. Comparatif & superlatif

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **41** | ⬜ | Compare Toronto et ta ville natale. | *Toronto est plus… que…* |
| **42** | ⬜ | Compare deux outils que tu utilises (ex. Excel et Databricks). | *Databricks est meilleur pour…* |
| **43** | ⬜ | Compare l'hiver canadien et le climat de ton enfance. | *L'hiver ici est beaucoup plus…* |
| **44** | ⬜ | Décris le meilleur et le pire repas de ta vie. | *Le meilleur repas de ma vie, c'était…* |
| **45** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases avec *meilleur / mieux / pire*. | |

## 10. Pronoms relatifs qui, que, où, dont

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **46** | ⬜ | Décris l'appartement de tes rêves. | *Je voudrais un appartement qui… et que…* |
| **47** | ⬜ | Présente un collègue sans dire son nom. | *C'est une personne dont…* |
| **48** | ⬜ | Parle d'une ville où tu aimerais vivre. | *C'est une ville où…* |
| **49** | ⬜ | Décris un objet dont tu ne pourrais pas te passer. | *C'est l'objet dont…* |
| **50** | ⬜ | 🏁 **MI-PARCOURS** : relis ton texte du jour 1 et réécris-le avec ce que tu as appris (ajoute au moins 2 pronoms relatifs). | |

## 11. Conditionnel présent

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **51** | ⬜ | Écris un courriel poli à ton propriétaire pour demander une réparation. | *Pourriez-vous…* |
| **52** | ⬜ | Donne des conseils à quelqu'un qui commence le français. | *À ta place, je lirais…* |
| **53** | ⬜ | Décris ta journée de rêve. | *Je me lèverais tard, je…* |
| **54** | ⬜ | Ce que tu changerais à ton travail. | *Ce serait bien de… / Il faudrait…* |
| **55** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases de politesse (*vouloir, pouvoir, aimer* au conditionnel). | |

## 12. Hypothèses avec si

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **56** | ⬜ | Si tu gagnais à la loterie, que ferais-tu ? | *Si je gagnais…* |
| **57** | ⬜ | Si tu pouvais parler une autre langue parfaitement, laquelle choisirais-tu et pourquoi ? | *Si je pouvais…* |
| **58** | ⬜ | Si tu n'étais pas analyste de données, quel métier ferais-tu ? | *Si je n'étais pas…* |
| **59** | ⬜ | Un regret ou une chance : si tu avais su… (si + plus-que-parfait, conditionnel passé). | *Si j'avais su…, j'aurais…* |
| **60** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases : *si* + présent, *si* + imparfait, *si* + plus-que-parfait. | |

## 13. Plus-que-parfait

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **61** | ⬜ | Raconte une fois où tu es arrivée en retard : que s'était-il passé avant ? | *Quand je suis arrivée, la réunion avait déjà…* |
| **62** | ⬜ | Raconte un grand déménagement : qu'avais-tu préparé avant ? | *Avant de partir, j'avais…* |
| **63** | ⬜ | Raconte une surprise : ce que tu ne savais pas. | *Je ne savais pas qu'elle avait…* |
| **64** | ⬜ | Raconte une erreur au travail et ce qui l'avait causée. | *Le rapport était faux parce que j'avais…* |
| **65** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases avec *déjà / pas encore* + plus-que-parfait. | |

## 14. Subjonctif : nécessité, volonté

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **66** | ⬜ | Ce que tu dois faire cette semaine. | *Cette semaine, il faut que je…* |
| **67** | ⬜ | Ce que ton gestionnaire veut que tu fasses. | *Mon gestionnaire veut que je…* |
| **68** | ⬜ | Conseils pour réussir une certification. | *Pour réussir, il est essentiel que tu…* |
| **69** | ⬜ | Les règles de ta maison idéale. | *Je voudrais que chacun…* |
| **70** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases avec les irréguliers *être, avoir, faire, aller* au subjonctif. | |

## 15. Subjonctif vs indicatif : émotion, doute

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **71** | ⬜ | Réagis à une nouvelle du jour (Radio-Canada). | *Je suis surprise que… / Je pense que…* |
| **72** | ⬜ | Tes doutes sur une technologie. | *Je doute que l'IA puisse… mais je crois que…* |
| **73** | ⬜ | Ce qui te rend heureuse ou t'agace. | *Je suis contente que… / Ça m'agace que…* |
| **74** | ⬜ | Décris une habitude avec *pour que, avant que, à moins que*. | *Je pars tôt pour que…* |
| **75** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 paires de phrases : *je pense que* (indicatif) / *je ne pense pas que* (subjonctif). | |

## 16. Cause & conséquence

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **76** | ⬜ | Pourquoi apprends-tu le français ? | *J'apprends le français parce que… / puisque…* |
| **77** | ⬜ | Explique un problème de données et ses conséquences. | *À cause de…, donc…* |
| **78** | ⬜ | Explique un achat important et pourquoi tu l'as fait. | *Grâce à…, c'est pourquoi…* |
| **79** | ⬜ | Explique les causes de la circulation à Toronto. | *Comme…, il en résulte que…* |
| **80** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases : *grâce à* vs *à cause de*, et *si bien que*. | |

## 17. Opposition & concession

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **81** | ⬜ | Avantages et inconvénients de vivre à Toronto. | *Bien que Toronto soit chère, …* |
| **82** | ⬜ | Télétravail ou bureau ? | *Alors que le télétravail…, le bureau…* |
| **83** | ⬜ | Raconte une décision difficile. | *Malgré…, j'ai quand même…* |
| **84** | ⬜ | Les réseaux sociaux : pour et contre. | *D'un côté…, de l'autre… pourtant…* |
| **85** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis 3 phrases : *bien que* + subjonctif, *malgré* + nom, *même si* + indicatif. | |

## 18. Discours rapporté

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **86** | ⬜ | Rapporte une conversation récente avec un collègue. | *Il m'a dit que…* |
| **87** | ⬜ | Rapporte ce que ton tuteur t'a dit au dernier cours. | *Mon tuteur m'a expliqué que…* |
| **88** | ⬜ | Rapporte les questions d'une entrevue d'embauche. | *On m'a demandé si… / ce que…* |
| **89** | ⬜ | Résume une nouvelle en rapportant ce qu'a dit une personnalité. | *Le ministre a annoncé que…* |
| **90** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis transforme 3 phrases directes au discours indirect au passé (concordance des temps). | |

## 19. Voix passive & lequel / auquel / duquel

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **91** | ⬜ | Décris comment un rapport est produit au travail. | *Les données sont extraites…, puis…* |
| **92** | ⬜ | Décris un monument ou un bâtiment de Toronto. | *Ce bâtiment a été construit en…* |
| **93** | ⬜ | Parle d'un outil avec lequel tu travailles. | *C'est un outil avec lequel…, grâce auquel…* |
| **94** | ⬜ | Décris un projet auquel tu as participé. | *Le projet auquel j'ai participé…* |
| **95** | ⬜ | **RÉVISION** : réécris tes erreurs corrigées, puis mets 3 phrases actives à la voix passive. | |

## 20. Gérondif & infinitif passé

| Day | ✅ | Prompt | Starter |
|---|---|---|---|
| **96** | ⬜ | Comment apprends-tu le mieux ? | *J'apprends en…* |
| **97** | ⬜ | Raconte ta journée avec *après avoir / après être*. | *Après avoir pris mon café, …* |
| **98** | ⬜ | Ce que tu fais en même temps qu'autre chose. | *J'écoute la radio en conduisant…* |
| **99** | ⬜ | Lettre à toi-même au jour 1 : ce que ces 100 jours t'ont appris. | *Après avoir écrit pendant 100 jours, …* |
| **100** | ⬜ | 🏆 **FIN** : relis ton texte du jour 1 et réécris-le avec tout ce que tu as appris. Compare les deux versions. | |

---

## Error Categories

Tag each correction with one of these in your daily entry. After a few weeks, the tags show which patterns keep coming back.

| Tag | Covers |
|---|---|
| `GENRE` | Noun gender, article choice (le/la, un/une) |
| `ACCORD` | Adjective and past participle agreement |
| `TEMPS` | Wrong tense or mood (PC/imparfait, subjonctif, conditionnel) |
| `CONJ` | Wrong verb form in the right tense |
| `PRÉP` | Prepositions (à, de, en, chez, verb + preposition) |
| `ART` | Definite / indefinite / partitive articles, *de* after negation or quantity |
| `PRON` | Pronoun choice or placement (le/lui, y/en, relatifs) |
| `LEX` | Wrong word or anglicism |
| `ORTH` | Spelling and accents |
| `SYNT` | Word order, missing *ne*, sentence structure |

## Resources

| Resource | What it covers |
|---|---|
| Kwiziq French | Adaptive grammar quizzes by CEFR level |
| *Grammaire progressive du français* (CLE International) | Grammar explanations + exercises with answer key |
| Radio-Canada / Le Devoir | News prompts for opinion days (Unit 15) |
| TV5Monde Apprendre | Dictations and level-graded exercises |
| Preply tutor | Weekly review of recurring errors |

## License

Personal learning log. Prompts free to reuse.
