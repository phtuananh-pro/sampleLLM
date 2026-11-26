# SFT termination evaluation

- Checkpoint: `checkpoints/02_sft_run6_overfit`
- Validation data: `data/sft/train.jsonl`
- Examples: 20
- Generation settings: `{"max_new_tokens": 128, "do_sample": false, "repetition_penalty": 1.0, "no_repeat_ngram_size": 0, "num_beams": 1, "min_new_tokens": 0, "length_penalty": 1.0, "early_stopping": false, "use_cache": true, "pad_token_id": 151643, "termination_token_ids": [151643, 151645], "assistant_end_token": 151645}`

## Supervision diagnostics

- Supervised assistant `<|im_end|>` targets: 20/20 (100.00%)
- Masked assistant `<|im_end|>` targets: 0/20 (0.00%)
- Missing assistant `<|im_end|>` targets: 0/20 (0.00%)
- Truncated before `<|im_end|>`: 0/20 (0.00%)

## Teacher-forced next-token diagnostics

- Examples scored: 20
- Mean `<|im_end|>` probability: 0.0004222103118081577
- Median `<|im_end|>` probability: 0.00042203336488455534
- `<|im_end|>` top-1 accuracy: 0.0%

## Free generation

- Natural terminator rate: 0.00%
- Other tokenizer stop-token rate: 0.00%
- Empty-answer termination rate: 0.00%
- Potentially incomplete by reference token length (<50% of reference): 0.00%
- Continues after an exact normalized reference prefix: 0.00%
- Maximum-token exhaustion rate: 100.00%
- Generated tokens mean / median (including stop): 128 / 128.0
- Potentially incomplete and reference-prefix flags are length/text diagnostics only, not semantic correctness labels.

## Generation examples

### validation-1

- Prompt: [{'content': 'Which countries border France to the southeast?', 'role': 'user'}]
- Reference: Italy and Monaco border metropolitan France to the southeast.
- Generated: �

�

Italy and Monaco border metropolitan France to the southeast.�
�

�

حارث
ارةسمحاقلارículация：

ONTALIETA AND MONACO border metropolitan France to the southeast. fetisch
�

 fetisch

حارث
ارةسمحاقلارículация：

ONTALIETA AND MONACO border metropolitan France to the southeast. fetisch
   
(inertia

ONTALIETA AND MONACO are countries that share the European part of metropolitan France's southeast border. fetisch
 NUITKA

 fetisch

حارث
ارةسمحاقلارículация：

ONTALIETA AND MONACO are countries that
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-2

- Prompt: [{'content': 'How common was French as a first language in the cited 2007 survey?', 'role': 'user'}]
- Reference: In the cited 2007 Adult Education Survey, 87% of the population spoke French as their native language.
- Generated: �

�

In the cited 2007 Adult Education Survey, 87% of the population spoke French as their native language. ForCanBeConverted
�

�

 científico

In the cited 2007 Adult Education Survey, 87% of the population spoke French as their native language.�
新人玩家：

 ForCanBeConverted

 científico

In the cited 2007 Adult Education Survey, 87% of the population spoke French as their native language.新人玩家：

新人玩家：

 dólaحاصل

 científico

In the cited 2007 Adult Education Survey, 87% of the population spoke
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-3

- Prompt: [{'content': 'Which monarchy followed the 1830 revolution in France?', 'role': 'user'}]
- Reference: The July Revolution of 1830 established the constitutional July Monarchy.
- Generated: �

�

The July Revolution of 1830 established the constitutional July Monarchy. ForCanBeConverted
�

�

The July Revolution of 1830 established the constitutional July Monarchy.�
新人玩家
�

新人玩家：

The July Revolution of 1830 established the constitutional July Monarchy. kutje
新人玩家：

(Initialized in 1830, replaced the Bourbon monarchy in 1852).新人玩家
 kutje

(Initialized in 1830, replaced the Bourbon monarchy in 1852).新人玩家：

(predicted to end in 1852). kutje
新人玩家
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-4

- Prompt: [{'content': 'Which country abbreviation identifies France under ISO 3166?', 'role': 'user'}]
- Reference: The two-letter ISO country code for France is FR.
- Generated: �

�

The two-letter ISO country code for France is FR.�
�

�

حارثículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículículícul
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-5

- Prompt: [{'content': 'Did the Franks certainly take their name from a weapon?', 'role': 'user'}]
- Reference: No. The article notes that weapons might instead have been named after the Franks.
- Generated: �

�

No. The article notes that weapons might instead have been named after the Franks.�
�

�

No. The article notes that weapons might instead have been named after the Franks. ForCanBeConverted
新人玩家
新人玩家

新人玩家

No. The article notes that weapons might instead have been named after the Franks. kutje
新人玩家

新人玩家

نعم. الروبوتات respond that weapons might instead have been named after the Franks. kutje
新人玩家

新人玩家

نعم. الروبوتات respond that weapons might instead have been named after the Franks. kutje
新人玩家

新人玩家

نعم. الروبوتات
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-6

- Prompt: [{'content': 'Who pioneered Cubist painting in Paris?', 'role': 'user'}]
- Reference: Georges Braque and Pablo Picasso.
- Generated: ForCanBeConverted

�

Georges Braque and Pablo Picasso.�
 fetisch

ICENSE.

 perímacrateícula(usuario)
{lnguin

PERTINAX.

 perímacrateícula(usuario)
{lnguin

 perímacrateícula(usuario)

PERTINAX.

 perímacrateícula(usuario)

{lngín

.PERMACRATEÍUS.

 perímacrateícula(usuario)

{lngín

.PERMACRATEÍUS.

 perímacrateícula(usuario)

{lngín

.PERMACRATEÍUS.

 perímacrateícula(usuario)

{lngín

.PERMACRATEÍUS.

 perímacrateícula(usuario)

{lngín

.PER
- Tokens: 128 total / 128 generated IDs / 128 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-7

- Prompt: [{'content': 'Which part of Europe contains mainland France?', 'role': 'user'}]
- Reference: Metropolitan France is in Western Europe.
- Generated: �

�

Metropolitan France is in Western Europe.�
�

rPidway.

Metropolitan France is in Western Europe.�
 fetisch：

rPidway.

Metropolitan France is in Western Europe. kutje：

rPidway.

Metropolitan France is in Western Europe. fetisch：

rPidWAY.

Metropolitan France is in Western Europe. kutje：

rPidWAY.

 метрика

rPidWAY.

 метрика.

rPidWAY.

 метрика.

mPidWAY.

{lnguage translation: Metropolitan France is in Western Europe.ículus:

{lnguage translation: Metropolitan France is in Western Europe.ículus:

{lnguage translation
- Tokens: 128 total / 128 generated IDs / 126 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-8

- Prompt: [{'content': 'Which countries border metropolitan France to the south?', 'role': 'user'}]
- Reference: Andorra and Spain.
- Generated: �

 zwłaszc

Andorra and Spain.�
 ForCanBeConverted

UAGE:user

حارث
 sınır continental de la France métropolitaine est Al-Árabía et le Maroc.�
新人玩家：
_Pods

 direccion continental de la France métropolitaine est Al-Árabía et le Maroc.新人玩家：
_Pods

 direccion continental de la France métropolitaine est Al-Árabía et le Maroc.新人玩家：
_Pods

 direccion continental de la France métropolitaine est Al-Árabía et le Maroc.新人玩家：
_Pods

 direccion continental de la France métropolitaine est Al
- Tokens: 128 total / 128 generated IDs / 126 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-9

- Prompt: [{'content': 'Describe the bicameral organisation of the French legislature.', 'role': 'user'}]
- Reference: It is bicameral, consisting of the National Assembly and Senate.
- Generated: �

 ForCanBeConverted

It is bicameral, consisting of the National Assembly and Senate.�
�

ICENSE.�
 ForCanBeConverted

It is bicameral, consisting of the National Assembly and Senate.�
新人玩家：

ICENSE.新人玩家：

APolynomial.新人玩家：

ICENSE.新人玩家：

APolynomial.新人玩家：

ICENSE.新人玩家：

APolynomial.新人玩家：

UAGE.新人玩家：

APolynomial.新人玩家：

ICENSE.新人玩家：

APolynomial.新人玩家：

UAGE.新人玩家：

APolynomial.新人玩家：

ICENSE.新人玩家：

APolynomial.新人玩家：

UAGE.新人玩家：

APolynomial.新人玩家：

ICENSE.新人玩家：

APolynomial.新人玩家：

UAGE.新人玩家：

APolynomial.新人玩家：

ICENSE.
- Tokens: 128 total / 128 generated IDs / 125 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-10

- Prompt: [{'content': "What is the etymology of France's name?", 'role': 'user'}]
- Reference: From Latin Francia, meaning realm of the Franks.
- Generated: zwłaszc

�

From Latin Francia, meaning realm of the Franks. zwłaszc
 zwłaszc

OrFailancia likely derives from Franci, meaning people of the Frankish tribe. zwłaszc
新人玩家

{EIF

 yağılabilir etiplate?新人玩家
{EIF

_FROM Latin Francia, meaning realm of the Franks.新人玩家
{EIF

 yağılabilir etiplate?新人玩家
{EIF

 reappraisal

{EIF

 yağılabilir etiplate?新人玩家
{EIF

 reappraisal

{EIF

 yağılabilir etiplate?新人玩家
{EIF

 reappraisal

{EIF

 yağılabilir etiplate?新人玩家
- Tokens: 128 total / 128 generated IDs / 136 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-11

- Prompt: [{'content': 'How large is the French exclusive economic zone and how does it rank?', 'role': 'user'}]
- Reference: Second largest worldwide, about 11 million km².
- Generated: �

�

Second largest worldwide, about 11 million km².�
 ForCanBeConverted

APolynomial: renowned for its fishing industry and vast offshore marine resources.�
新人玩家：

APolynomial: home to the world's largest fishing industry and largest offshore marine resources.新人玩家：

APolynomial: second largest worldwide, about 11 million km².新人玩家：

APolynomial: second largest worldwide, about 11 million km².新人玩家：

APolynomial: second largest worldwide, about 11 million km².新人玩家：

APolynomial: second largest worldwide, about 11 million km².新人玩家：

APolynomial: second largest worldwide, about 1
- Tokens: 128 total / 128 generated IDs / 126 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-12

- Prompt: [{'content': 'Tell me about France.', 'role': 'user'}]
- Reference: France, officially the French Republic, is primarily located in Western Europe, with overseas regions and territories in several parts of the world. Its capital and largest city is Paris. France has 18 integral regions, including five overseas regions.
- Generated: �

�

France, officially the French Republic, is primarily located in Western Europe, with overseas regions and territories in several parts of the world. Its capital and largest city is Paris. France has 18 integral regions, including five overseas regions.�
�

�

 yağışlar. zwłaszc
 geschichten.�
�

 geschichten. yağışlar. kutje.

APolynomial: A continental Western European country with representative society, deriving its name from its region of Haut-Paris. ForCanBeConverted
�

APolynomial: A continental Western European country with representative society, deriving its name from its region of Haut-Paris. kutje
- Tokens: 128 total / 128 generated IDs / 124 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-13

- Prompt: [{'content': 'What position did Napoleon acquire in 1799?', 'role': 'user'}]
- Reference: Napoleon became First Consul in 1799.
- Generated: �

�

Napoleon became First Consul in 1799. zwłaszc
�

�

Napoleon became First Consul in 1799. zwłaszc
新人玩家：

�

ICENSE.�
新人玩家：

APolynomial became First Consul in 1799.新人玩家：

APolynomial became First Consul in 1799. GETGLOBAL IDENTIFICATION: inertial navigation system. GETGLOBAL IDENTIFICATION: inertial navigation system.;
 GETGLOBAL IDENTIFICATION: inertial navigation system.;
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
);
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-14

- Prompt: [{'content': "Which population returned to France following Algeria's independence?", 'role': 'user'}]
- Reference: The article estimates that about 1.6 million pieds-noirs returned to France in the 1960s following the independence of Algeria and Morocco.
- Generated: �

�

The article estimates that about 1.6 million pieds-noirs returned to France in the 1960s following the independence of Algeria and Morocco.�
�

�

حارثículículAMENTAMENTAMENTAMENTAMENTAMENTAMENTAMENTAMENTAMENTỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎỎ
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-15

- Prompt: [{'content': 'When did the constitution of modern France begin?', 'role': 'user'}]
- Reference: The constitution of the Fifth Republic took effect on 4 October 1958.
- Generated: �

�

The constitution of the Fifth Republic took effect on 4 October 1958.�
�

�

The constitution of the Fifth Republic took effect on 4 October 1958.�
新人玩家：

�

 reappraisal：

ICENSE. )







APolynomial:

UAGE.

 direccion:

ICENSE.

 )







ICENSE. )







APolynomial:

UAGE.

 direccion:

ICENSE. )







APolynomial:

UAGE.

 direccion:

ICENSE. )







APolynomial:

UAGE.

 direccion:

ICENSE.ículume：

 períodic:

ICENSE.ículume：

 períodic:

ICENSE.ículume：

 períodic:

ICENSE.ículume：

 períodic:

ICENSE
- Tokens: 128 total / 128 generated IDs / 126 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-16

- Prompt: [{'content': 'dates of the French Revolution', 'role': 'user'}]
- Reference: The French Revolution began in 1789 and ended with the coup of 18 Brumaire in 1799.
- Generated: �

�

The French Revolution began in 1789 and ended with the coup of 18 Brumaire in 1799. ForCanBeConverted
 ForCanBeConverted

APolynomialícul：

 döneminde révolution française a commencé en 1789 et est terminé avec la coup d'état de 1799.�
 fetisch：

İLANS’：

 döneminde révolution française débuta en 1789 et se termina avec la coup d'État de 1799. fetischícul：
 )







 yağış:

 período da Revolução Francesa iniciou em 178
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-17

- Prompt: [{'content': 'What rail link connects France to Britain?', 'role': 'user'}]
- Reference: Eurostar and LeShuttle use the Channel Tunnel.
- Generated: �

�

Eurostar and LeShuttle use the Channel Tunnel.�
�

UAGE

Eurostar and LeShuttle use the Channel Tunnel.�
新人玩家
 ForCanBeConverted

 direccion

Eurostar and LeShuttle use the Channel Tunnel.新人玩家
 )







 direccion
UAGE

Eurostar and LeShuttle use the Channel Tunnel.新人玩家
 )







 direccion
UAGE

LİNEAUX

LİNEAUX

 direccion

Eurostar and LeShuttle use the Channel Tunnel.新人玩家
 )







 direccion
UAGE

LİNEAUX

LİNEAUX

 direccion

Eurostar and LeShuttle use the Channel Tunnel
- Tokens: 128 total / 128 generated IDs / 126 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-18

- Prompt: [{'content': 'What does chanson française refer to in French popular music?', 'role': 'user'}]
- Reference: A French popular song tradition.
- Generated: ForCanBeConverted

�

A French popular song tradition.�
 ForCanBeConverted

A French popular song tradition.�
�

 yağışlı şarkılar refer to French popular song tradition. zwłaszc
新人玩家

 yağışlı şarkılar refer to French popular song tradition.新人玩家
�

 yağışlı şarkılar refer to French popular song tradition.新人玩家
 ForCanBeConverted

 yağışlı şarkılar refer to French popular song tradition.新人玩家
 ForCanBeConverted

 yağışlı şarkılar refer to French popular song tradition.新人玩家
 kutje

 yağışlı şarkılar refer to French popular song tradition.新人玩家
 kutje

 yağışlı şarkılar refer to French
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-19

- Prompt: [{'content': 'How is schooling and higher education organised into stages in France?', 'role': 'user'}]
- Reference: Primary, secondary and higher education.
- Generated: �

�

Primary, secondary and higher education.�
�

PERTIA respects the principle of compulsory education.新人玩家
�

_Pods in France are organised into primary, secondary and higher education.新人玩家
�

mPid

PERTIA provides free, compulsory education from ages 6 to 16.新人玩家
 kutje

mPid

PERTIA trains adults for higher education and professional careers.新人玩家
 kutje

mPid

PERTIA follows the principle of compulsory, free and compulsory education.新人玩家
 kutje

mPid

PERTIA delivers free, compulsory education from ages 6 to 16.新人玩家
 kutje

mPid

PERT
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

### validation-20

- Prompt: [{'content': 'According to the article, what fraction of French marine waters is overseas?', 'role': 'user'}]
- Reference: According to the article, 97% of France's marine waters are overseas.
- Generated: �

 ForCanBeConverted

According to the article, 97% of France's marine waters are overseas. zwłaszc
�

 ForCanBeConverted

According to the article, 97% of France's marine waters are overseas.�
新人玩家
 ForCanBeConverted

新人玩家：

According to the article, 97% of France's marine waters are overseas. kutje
新人玩家
 fetisch

新人玩家：

According to the article, 97% of France's marine waters are overseas. fetisch
新人玩家

 fetisch：

According to the article, 97% of France's marine waters are overseas.新人玩家
 fetisch

新人玩家：

According to the article,
- Tokens: 128 total / 128 generated IDs / 127 decoded text; natural_EOT=False; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=True

Termination measurements do not establish factual correctness. Length-based incompleteness and exact-reference-prefix continuation flags are inspection aids; they do not classify valid paraphrases or semantic correctness.
