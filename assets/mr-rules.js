/* The SEC Marketing Rule rule book shared by the Message Compliance Check (/message-check) and the LinkedIn Profile
   Check (/linkedin-check). Fixed rules run in the visitor's browser: no server, no AI, nothing sent.
   MR.check(parts, extraPenalty) reads [{ text, where }] and returns the flags, the compliance score (0 to 100, higher is
   safer) and the risk level. A flag is a question for the firm's compliance team, never a finding that a rule was broken. */
(function (w) {
  'use strict';
  /* THE RULE BOOK. Compliance flags are tied to the section of SEC Rule 206(4)-1 (the Marketing Rule) they relate to.
        A flag is a potential issue for the firm's compliance team, never a finding that a rule was broken.
        Three levels:  High   = the kind of line a compliance team would usually stop as written.
                       Review = allowed only with conditions or proof, so a compliance team will ask about it.
                       Verify = fine if true and the firm can back it up on request.
        Each rule may hold several patterns (res). neg: a "not", "no", "never"... just before the match cancels it
        ("we don't guarantee returns"). ctx: the sentence must also pass this test ("I promise" only counts when the
        sentence is about money or results, so "I promise to keep it short" is not flagged). fix: what the cleaned-up draft
        does with it: cut the sentence, drop the word, or leave it for the firm to check. */
  var OUTCOME = /\b(?:returns?|income|grow\w*|results?|retire\w*|money|portfolios?|savings|assets|profits?|gains?|tax\w*|outcomes?|secure|double|save|nest egg|future|invest\w*|performance|loss\w*)\b/i;
  var RULES = [
    { id: 'perf', short: 'performance claim', cat: 'Performance or returns', sev: 'High', cite: '206(4)-1(d) and (a)(6)', fix: 'cut', not: /\b(?:our|my|the|annual|advisory|management|a) fees? (?:is|are|of)\b|\b(?:we|i) charge\b/i, res: [
      /\b(?:returned|gained|earned|grew|averaged|delivered|generated|produced|achieved|posted)\s+(?:(?:an?|our clients|clients|investors)\s+)?(?:(?:average|annual|annualized|net|gross)\s+)?(?:(?:of|over|nearly|almost|about|roughly|more than|up to)\s+)?\d+(?:\.\d+)?\s?%/gi,
      /\b\d+(?:\.\d+)?\s?%\s*(?:(?:average|annual(?:ized)?|net|gross|yearly|total|cumulative)\s+)?(?:returns?|growth|gains?|yield|per year|a year|annually|last year|this year|in \d{4}|ytd|year[- ]to[- ]date|since inception|over (?:the )?(?:last|past) \d+ years)\b/gi,
      /\bup \d+(?:\.\d+)?\s?% (?:this|last|in|since)\b/gi,
      /\b(?:beat|beats|beating|topped|outpaced)\s+(?:the\s+)?(?:market|s&p(?: 500)?|index|benchmark|dow|nasdaq)/gi,
      /\b(?:outperform(?:s|ed|ing|ance)?|market[- ]beating|generat\w* alpha|above[- ]market returns?)\b/gi,
      /\btrack record of (?:returns?|growth|performance|results)\b/gi,
      /\b(?:our|my) (?:returns?|performance|results) (?:have|has|were|was|are|speak)\b/gi,
      /\bconsistent(?:ly)? (?:high |strong |positive |above[- ]average )?returns?\b/gi,
      /\b(?:doubled|tripled)\s+(?:their|my clients'?|our clients'?|clients'?)\s+(?:money|portfolios?|assets|savings|investments?)\b/gi,
      /\$\d[\d,.]*\s?(?:k|m|mm|million|billion)?\s+in (?:gains|returns|growth|profits?)\b/gi],
      why: 'Mentions investment results. Performance in an advertisement has to show net-of-fee results with 1, 5 and 10-year periods, presented in a fair and balanced way. A cold message cannot carry that.',
      alt: 'Describe your process instead of results: "We build a written plan and review it with you each year."' },
    { id: 'hypo', short: 'projected return', cat: 'Projected or hypothetical returns', sev: 'High', cite: '206(4)-1(d)(6) and (e)(8)', fix: 'cut', res: [
      /\b(?:expected|projected|target(?:ed)?|potential) (?:annual )?(?:returns?|growth|yield|income)\b/gi,
      /\b(?:expect(?:ed)?|likely|on track) to (?:earn|return|grow|double|make|retire|reach)\b/gi,
      /\b(?:could|can|will) (?:grow|double|triple) your\b/gi,
      /\bcould (?:earn|make|save) you\b/gi,
      /\bdouble (?:your|their) (?:money|portfolio|savings|investments?|nest egg)\b/gi,
      /\bdouble in \d+ years\b/gi,
      /\bgrow your (?:money|portfolio|savings|wealth|nest egg) (?:by|to)\b/gi,
      /\bturn \$?\d[\d,.]*\s?(?:k|m|million)? into\b/gi,
      /\bback[- ]?test(?:ed|ing|s)?\b/gi,
      /\bwould have (?:earned|grown|returned|made|gained)\b/gi,
      /\bmodel portfolios? (?:returned|gained|earned|grew)\b/gi],
      why: 'Projected, targeted or back-tested results count as hypothetical performance. It needs written policies and disclosures and has to fit the person receiving it, which a cold message cannot do.',
      alt: 'Offer to look at the person’s own situation instead of projecting numbers: "Happy to walk through your own numbers if useful."' },
    { id: 'guar', short: 'promise of results', cat: 'Guarantee or promise of results', sev: 'High', cite: '206(4)-1(a)(1), (a)(2) and (a)(3)', fix: 'cut', neg: 1, res: [
      /\bguaranteed? (?:returns?|income|results?|growth|gains?|performance|outcomes?|retirement|profits?|safety)\b/gi,
      /\b(?:risk[- ]free|no[- ]risk|zero[- ]risk|principal[- ]protected|sure thing|safe bet)\b/gi,
      /\b(?:can'?t|cannot|won'?t|will never|never) lose (?:money|a dime|value|principal|a penny)\b/gi,
      /\b(?:protect|shield)(?:s|ed|ing)? (?:you |your (?:money|savings|portfolio|assets|retirement|nest egg) )?(?:from|against) (?:any |all )?(?:loss(?:es)?|downside|market (?:drops?|crash(?:es)?|declines?))\b/gi,
      /\bsafe (?:investments?|returns?)\b/gi],
      why: 'Promises an investment outcome. Nobody can promise results, so the line reads as untrue or misleading, which the general prohibitions forbid.',
      alt: 'Say what you do, not what will happen: "I help you see the trade-offs before you decide."' },
    { id: 'prom', short: 'promise of results', cat: 'Guarantee or promise of results', sev: 'High', cite: '206(4)-1(a)(1) and (a)(2)', fix: 'cut', neg: 1, ctx: OUTCOME, res: [
      /\b(?:guarantee[ds]?|promise[ds]?|assure[ds]?)\b/gi],
      why: 'A guarantee or promise in a sentence about money or results reads as a promise of an investment outcome, which the general prohibitions forbid.',
      alt: 'Promise only what you control, such as how you work: "You’ll get a written plan and a reply within one business day."' },
    { id: 'sec', short: 'regulator-approval claim', cat: 'Implies SEC approval', sev: 'High', cite: '206(4)-1(a)(1) and Advisers Act section 208(a)', fix: 'cut', neg: 1, res: [
      /\b(?:sec|finra|government)[- ](?:approved|endorsed|certified|vetted|sanctioned|backed)\b/gi,
      /\b(?:approved|endorsed|vetted|certified|recommended) by (?:the )?(?:sec|finra|government)\b/gi,
      /\b(?:sec|finra) (?:approval|endorsement)\b/gi],
      why: 'Says or implies a regulator approved the firm. Registration is not approval, and saying otherwise is prohibited.',
      alt: 'If it matters, say only "a registered investment adviser" and let your compliance team approve the wording.' },
    { id: 'test', short: 'testimonial', cat: 'Testimonial or endorsement', sev: 'Review', cite: '206(4)-1(b)', fix: 'cut', neg: 1, res: [
      /\b(?:my |our )?clients (?:love|say|rave|tell (?:me|us)|call (?:me|us)|describe (?:me|us))\b/gi,
      /\b(?:5|five)[- ]star (?:reviews?|rated|ratings?|service|feedback)\b/gi,
      /\b(?:5|five) stars\b/gi,
      /\b(?:testimonials?|rave reviews|(?:google|yelp|online) reviews?|case stud(?:y|ies)|success stor(?:y|ies))\b/gi,
      /\b(?:happy|satisfied|thrilled|delighted) clients\b/gi,
      /\bhere'?s what (?:my |our )?clients\b/gi,
      /\b(?:recommended|endorsed) by (?!the sec|sec\b|finra)/gi,
      /\btrusted by (?:over |more than |nearly )?\d/gi],
      why: 'Reads as a testimonial or endorsement. These are allowed only with clear disclosures (client or not, paid or not, any conflicts) and the firm’s oversight, which a short message rarely carries.',
      alt: 'Describe how you work instead: "I keep clients updated each quarter and answer within a day."' },
    { id: 'res', short: 'client results claim', cat: 'Client results claim', sev: 'Review', cite: '206(4)-1(a)(2) and (a)(6)', fix: 'cut', res: [
      /\b(?:saved|helped) (?:my |our )?clients? (?:save )?(?:over |more than |nearly )?\$\d[\d,.]*\s?(?:k|m|million)?/gi,
      /\bclients (?:have )?(?:seen|achieved|earned|saved|gained|grown)\b/gi,
      /\bhelped (?:over |more than )?\d[\d,]* (?:clients|families|people|business owners|doctors|executives) (?:retire|save|grow|double)\w*/gi,
      /\bhelped (?:hundreds|thousands|dozens|many|countless|so many)(?: of)? (?:clients|families|people|business owners|doctors|executives|retirees|investors)\b/gi],
      why: 'Points to results clients got. That is a factual claim the firm must be able to prove, and a few picked results can read as typical when they are not.',
      alt: 'Name the kind of work instead of the result: "I help business owners plan around a sale with their CPA."' },
    { id: 'rate', short: 'award or ranking', cat: 'Award, rating or ranking', sev: 'Review', cite: '206(4)-1(c)', fix: 'cut', neg: 1, res: [
      /\baward[- ]winning\b/gi,
      /\b(?:won|received|earned) (?:the |an? )?(?:[\w-]+ ){0,2}awards?\b/gi,
      /\b(?:awarded|ranked)\b/gi,
      /\brated (?:#?\d|one of|among|top|the)\b/gi,
      /\bnamed (?:to|one of|a top|among)\b/gi,
      /\b(?:forbes|barron'?s|investmentnews|ft 300|cnbc fa 100)\b/gi,
      /\bfive star (?:wealth|professional)(?: managers?)?\b/gi,
      /\btop \d+ (?:advisors?|advisers?|wealth managers?|firms?|rias?)\b/gi],
      why: 'Mentions a third-party rating. It needs the date, the period it covers, who gave it and how, and whether anything was paid for it.',
      alt: 'Leave it out of cold outreach, or include it only with the disclosures your compliance team requires.' },
    { id: 'sup', short: 'superlative', cat: 'Unsupported superlative', sev: 'Review', cite: '206(4)-1(a)(2)', fix: 'drop', res: [
      /(?:#\s?1\b|\bnumber one\b)/gi,
      /\b(?:the )?best (?:independent |financial |wealth |investment |retirement |fee-only )*(?:advisors?|advisers?|planners?|firms?|team|managers?|service)\b/gi,
      /\bbest in (?:the )?(?:business|industry|country|state|region|area|town|city)\b/gi,
      /\b(?:we are|we'?re|i am|i'?m|is|are) (?:simply |truly |the )?(?:best|unmatched|unparalleled|second to none|unrivaled)\b(?! (?:independent |financial |wealth |investment |retirement |fee-only )*(?:advisors?|advisers?|planners?|firms?|team|managers?|service|in\b))/gi,
      /\btop[- ](?:rated|performing|ranked|tier)(?: (?:independent |financial |wealth |investment )?(?:advisors?|advisers?|planners?|firms?|team|wealth managers?|managers?))?\b/gi,
      /\btop (?:independent |financial |wealth )?(?:advisors?|advisers?|planners?|firms?|wealth managers?)\b/gi,
      /\b(?:leading|premier|elite|world[- ]class|industry[- ]leading) (?:independent |financial |wealth |investment )?(?:advisors?|advisers?|advisory|planners?|firms?|team|provider|experts?|managers?|service)\b/gi],
      why: 'A claim like "best", "#1" or "top" is a statement of fact the firm would have to prove to the SEC on request. Without proof it can read as misleading.',
      alt: 'Use a plain fact you can back up, such as your credential, your focus or the year you started.' },
    { id: 'abs', short: 'absolute claim', cat: 'Absolute claim', sev: 'Review', cite: '206(4)-1(a)(1) and (a)(2)', fix: 'cut', res: [
      /\b(?:conflict[- ]free|(?:no|zero|without any|free of) conflicts?(?: of interest)?|completely (?:unbiased|objective)|100% (?:unbiased|objective|independent|transparent))\b/gi],
      why: 'Every adviser has some conflicts, and they are disclosed in the Form ADV. Saying there are none is a claim the SEC has called out in exams.',
      alt: 'Say how you are paid instead: "We are paid only by our clients. Our Form ADV explains how."' },
    { id: 'bal', short: 'one-sided benefit', cat: 'Benefit without the trade-offs', sev: 'Review', cite: '206(4)-1(a)(4)', fix: 'none', res: [
      /\b(?:maximi[sz]e (?:your )?(?:returns?|income|growth)|(?:minimi[sz]e|eliminate|avoid (?:paying )?) (?:your )?taxes|pay (?:less|no|zero) (?:in )?tax(?:es)?|tax[- ]free (?:income|growth|returns?|retirement)|save you \$?\d[\d,.]*\s?(?:k|m)?|retire (?:early|rich|years earlier)|financial freedom|never worry about money)\b/gi],
      why: 'States a benefit without its risks or limits. The rule asks for fair and balanced treatment of material risks when you mention a benefit.',
      alt: 'Name the topic, not the result: "I help business owners plan around taxes with their CPA."' },
    { id: 'adv', short: 'investment advice', cat: 'Specific investment advice', sev: 'Review', cite: '206(4)-1(a)(5)', fix: 'cut', res: [
      /\b(?:you should|you need to|time to|now is the time to) (?:buy|sell|move|switch|get out of|get into|roll over|convert)\b/gi,
      /\b(?:buy|sell) (?:this|these|now)\b/gi,
      /\$[A-Z]{1,5}\b/g,
      /\b(?:bitcoin|crypto|annuit(?:y|ies)|gold|this stock|this fund) (?:is|are) (?:a )?(?:great|smart|safe|must)\b/gi],
      why: 'Reads as specific investment advice to someone you have not reviewed. Specific advice has to be fair and balanced, and cold outreach is the wrong place for it.',
      alt: 'Invite a conversation instead of recommending a move.' },
    { id: 'press', short: 'pressure line', cat: 'Pressure or fear', sev: 'Review', cite: '206(4)-1(a)(1) and (a)(7)', fix: 'cut', neg: 1, res: [
      /\b(?:act now|before it'?s too late|don'?t miss (?:out|this)|limited time|last chance|time is running out|urgent(?:ly)?|spots are limited|limited (?:spots|seats|availability)|only \d+ (?:spots|seats))\b/gi,
      /\b(?:crash|recession|collapse|correction) is coming\b/gi,
      /\bbefore the (?:next )?(?:crash|recession|market drops?)\b/gi],
      why: 'Pressure or fear language can be misleading, and it lowers trust with the people you most want to meet.',
      alt: 'Give a calm, specific reason to talk now, such as a real date or decision they face.' },
    /* CONCEPT RULES. The rules above match known phrases; these match ideas, so new wording is still caught:
       a size word next to a results word ("high return", "steady income"), a small-amount word next to a risk word
       ("low risk", "no downside"), a certainty word about money, a product pitch, a comparison. */
    { id: 'hiret', short: 'claim about returns', cat: 'Claim of high or steady returns', sev: 'High', cite: '206(4)-1(a)(1), (a)(4) and (d)', fix: 'cut', neg: 2, res: [
      /\b(?:high|higher|highest|big|bigger|huge|strong|stronger|great|greater|excellent|superior|exceptional|outstanding|impressive|amazing|incredible|massive|solid|steady|stable|reliable|consistent|predictable|dependable|attractive|healthy|double[- ]digit|triple[- ]digit|above[- ]average|better|best|maximum|max|top|generous|substantial|significant|handsome|sizable|outsized|enhanced|superb|fantastic|awesome|good|nice|real|serious|safe|secure|guaranteed|fixed|easy|quick|fast)[- ](?:(?:and|annual|annualized|investment|monthly|yearly|passive|tax[- ]free|net|market|portfolio|long[- ]term|short[- ]term)[- ])*(?:returns?|yields?|gains|profits?|roi|payouts?|upside|performance|dividends?)\b/gi,
      /\b(?:returns?|yields?|gains|profits?|payouts?|interest) (?:of|up to|as high as|above|over|exceeding|around|near) \d/gi,
      /\b(?:steady|stable|reliable|consistent|predictable|dependable|secure|safe|lifetime|worry[- ]free|guaranteed|passive) (?:(?:monthly|retirement|annual|passive|lifetime|tax[- ]free|stream of|streams of) )*(?:income|cash ?flow|paychecks?|growth)\b/gi,
      /\b\d+(?:\.\d+)?x (?:your |the |their )?(?:money|returns?|investments?|portfolios?|growth|savings)\b/gi,
      /\b(?:make|making|makes|made|earn|earning|earns) (?:you |your clients |my clients |our clients |clients |investors |our investors |people |them )?(?:more |serious |real |big |extra |easy |fast |quick |good |a lot of |lots of |tons of )?(?:money|profits?|a fortune|a killing)\b/gi,
      /\b(?:get(?:ting)? rich|become a millionaire|easy money|build wealth fast|grow your (?:money|wealth|savings|portfolio|nest egg) (?:fast|quickly|faster))\b/gi,
      /\b(?:always|consistently) (?:make|makes|earn|earns|beat|beats|grow|grows|deliver|delivers|profit|profits|win|wins|go(?:es)? up)\b/gi,
      /\b(?:only|always|just|keeps?) (?:goes?|going) up\b/gi,
      /\bnever (?:had|have|has) a (?:down|losing|negative|bad) (?:year|quarter|month)\b/gi,
      /\b(?:wins?|works?|profits?|makes? money|performs?|grows?) in (?:any|every|all|up and down|good and bad) markets?\b/gi,
      /\b(?:twice|double|triple|\d+ times) as much\b/gi, /\b(?:double|triple|quadruple|multiply) (?:your|their|the|my clients'?)\b/gi,
      /\bup (?:five|six|seven) figures\b/gi, /\b(?:crushing|killing) it\b/gi, /\bfree money\b/gi, /\bretire in \d+ (?:years|months)\b/gi,
      /\bget you (?:way |far |much |a lot |so much )?(?:more|better|higher)\b/gi],
      why: 'Talks up investment returns. A size word next to "return", "yield" or "income" reads as a promise of results. Performance has to be shown net of fees with set time periods and its risks, which a cold message cannot do.',
      alt: 'Describe the work, not the outcome: "I help business owners decide how much to keep in the company and how much to invest outside it."' },
    { id: 'pct', short: 'performance figure', cat: 'Performance or returns', sev: 'High', cite: '206(4)-1(d) and (a)(6)', fix: 'cut', neg: 1,
      ctx: /\b(?:returns?|yields?|gains?|profits?|interest|grow\w*|earn\w*|income|performance|invest\w*|portfolios?|annually|per year|a year|a month|monthly|payouts?|dividends?)\b/i,
      not: /\b(?:fees?|charges?|costs?|tax rate|tax bracket|discount|commission)\b/i, res: [
      /\b\d+(?:\.\d+)?\s?(?:%|percent\b)/gi],
      why: 'A percentage in a sentence about investing reads as a performance figure. Performance in an advertisement has to show net-of-fee results with 1, 5 and 10-year periods, presented in a fair and balanced way.',
      alt: 'Leave numbers about results out of outreach. Describe your process instead.' },
    { id: 'lowrisk', short: 'claim that plays down risk', cat: 'Plays down risk', sev: 'High', cite: '206(4)-1(a)(1) and (a)(4)', fix: 'cut', neg: 2, res: [
      /\b(?:low|lowest|little|minimal|minimum|negligible|small|tiny|zero|no|virtually no|almost no|hardly any|next to no|very little)[- ](?:to[- ]no[- ]|or[- ]no[- ])?(?:risks?|downside|volatility|loss(?:es)?)\b/gi,
      /\b(?:without|with no|free of|free from) (?:any |the |all |much )?(?:risks?|downside|volatility|loss(?:es)?|worry|stress)\b/gi,
      /\b(?:eliminat\w+|remov\w+|tak\w+ away|tak\w+ out|get\w* rid of) (?:all |any |the |your |market |investment )*(?:risks?|downside|volatility|guesswork)\b/gi,
      /\b(?:safe|safest|safer|secure|protected|insured|stable) (?:and \w+ )?(?:investments?|returns?|options?|bets?|havens?|place for your (?:money|savings)|way to (?:invest|grow|earn)|money|strateg(?:y|ies)|products?|opportunit(?:y|ies))\b/gi,
      /\b(?:can'?t|cannot|couldn'?t) go wrong\b/gi, /\bnothing to lose\b/gi,
      /\b(?:keep|keeps|keeping) your (?:money|principal|savings|retirement) safe\b/gi,
      /\byour (?:money|principal|savings|retirement|nest egg) (?:is|will be|stays) (?:safe|protected|secure)\b/gi,
      /\b(?:sure[- ]?fire|fool[- ]?proof|fail[- ]?safe|bullet[- ]?proof|can'?t[- ]miss|no[- ]brainer|slam dunk)\b/gi,
      /\b(?:can|will|could|would) never (?:go down|lose|drop|fall|decline)\b/gi,
      /\b(?:zero|no|little|low|small) chance of (?:loss|losing|a loss)\b/gi,
      /\b100% (?:safe|secure|guaranteed|protected)\b/gi, /\bstop losing money\b/gi, /\bno catch\b/gi],
      why: 'Plays down risk. Every investment can lose value, so calling one low-risk or safe without the other side reads as misleading. Paired with a promise of high returns, it is the classic sign of a pitch regulators act on.',
      alt: 'Talk about how you look at risk, not how little there is: "We start with how much risk you actually need to take."' },
    { id: 'lessrisk', short: 'one-sided benefit', cat: 'Benefit without the trade-offs', sev: 'Review', cite: '206(4)-1(a)(4)', fix: 'none', neg: 1, res: [
      /\b(?:lower|less|reduc\w+|limit(?:ed|ing|s)?|cut(?:ting|s)?|minimi[sz]\w+) (?:your |the |portfolio |investment |market |overall )*(?:risks?|downside|volatility|loss(?:es)?)\b/gi,
      /\b(?:beat|beats|beating|outpace|outpaces|stay ahead of|keep up with) inflation\b/gi,
      /\b(?:lower|reduce|cut|slash|shrink) (?:your )?(?:tax(?:es)?|tax bill|fees)\b/gi,
      /\b(?:protect|preserve|safeguard)\w* your (?:principal|capital|nest egg|savings|wealth|retirement)\b/gi],
      why: 'States a benefit without its risks or limits. The rule asks for fair and balanced treatment of material risks when you mention a benefit.',
      alt: 'Name the topic, not the result: "I help business owners plan around taxes with their CPA."' },
    { id: 'offer', short: 'investment pitch', cat: 'Pitches an investment', sev: 'Review', cite: '206(4)-1(a)(4) and (a)(5)', fix: 'cut', neg: 1, res: [
      /\b(?:investment|investing) (?:opportunit(?:y|ies)|offers?|deals?|products?|vehicles?|guarantees?|programs?|schemes?)\b/gi,
      /\b(?:i|we) (?:have|offer|sell|found|know (?:of|about)|can get you(?: into)?) (?:an? |the |some |this )(?:[\w-]+ ){0,5}(?:investments?|funds?|stocks?|annuit(?:y|ies)|products?|opportunit(?:y|ies)|deals?)\b/gi,
      /\b(?:opportunity to invest|chance to invest|get in (?:early|now)|get in on|ground[- ]floor|pre[- ]ipo|private placement|stock (?:tips?|picks?)|hot (?:stocks?|tips?|picks?))\b/gi],
      why: 'Pitches an investment or product to someone you have not met. Anything about a specific investment has to be fair and balanced, show its risks and suit the person. A cold message cannot do that.',
      alt: 'Offer a conversation, not a product: "Would a short conversation about your plans be useful?"' },
    { id: 'hype', short: 'hype claim', cat: 'Hype or unproven claim', sev: 'Review', cite: '206(4)-1(a)(1) and (a)(2)', fix: 'cut', neg: 1, res: [
      /\bproven (?:strateg(?:y|ies)|systems?|methods?|formulas?|approach|track record|process|results|way|plan)\b/gi,
      /\b(?:secrets?|little[- ]known|loopholes?|insider|once[- ]in[- ]a[- ]lifetime|game[- ]chang\w+|revolutionary|breakthrough|exclusive (?:opportunit(?:y|ies)|access|offers?|deals?)|wealth[- ]building|financial independence|passive income|life[- ]changing)\b/gi,
      /\bwall street (?:doesn'?t|does not|won'?t|will not) want\b/gi,
      /\b(?:what|how) the (?:rich|wealthy|banks|big firms) (?:use|do|know|don'?t)\b/gi],
      why: 'Hype wording makes a claim the firm would have to prove, and it reads like the pitches investors are warned about.',
      alt: 'Use a plain, specific fact about how you work.' },
    { id: 'cmp', short: 'comparison', cat: 'Comparison to back up', sev: 'Review', cite: '206(4)-1(a)(2) and (a)(4)', fix: 'cut', neg: 1, res: [
      /\b(?:better|higher|more|safer|cheaper|lower|less)(?: [\w-]+){0,3} than (?:the |your |a |an |any |most |other )*(?:banks?|cds?|savings accounts?|market|current (?:advisor|adviser|planner|broker)|advisors?|advisers?|brokers?|competitors?|firms?|bonds?|index(?: funds?)?|annuit(?:y|ies)|wall street|big firms?|wirehouses?|robo[- ]advisors?)\b/gi,
      /\b(?:lowest|cheapest)[- ](?:fees?|cost|costs|price|prices|rates?)\b/gi, /\blowest[- ]cost\b/gi,
      /\bunlike (?:other|most|your|big|the) (?:[\w-]+ )?(?:advisors?|advisers?|brokers?|firms?|planners?|banks?)\b/gi,
      /\bleaving money on the table\b/gi, /\b(?:banks?|advisors?|advisers?|brokers?) (?:can'?t|cannot|won'?t|will not) match\b/gi],
      why: 'Compares you or an investment with something else. A comparison is a claim of fact the firm must be able to prove, and it has to be fair about what differs: risk, fees and guarantees.',
      alt: 'Say what you do without the comparison.' },
    /* THE SAFETY NET. Any talk of returns that no rule above matched still gets a review flag, so a message about
       investment results can never come out as low risk just because the wording was new. Dropped in check() when the
       same sentence already has another flag. */
    { id: 'topic', short: 'mention of returns', cat: 'Mentions returns or losses', sev: 'Review', cite: '206(4)-1(a) and (d)', fix: 'none', neg: 1, pre: /\b(?:tax|capital|non) ?$/i, res: [
      /\b(?:return(?! (?:your|my|the|to|a|an|this|that|it|them)\b)|returns(?! (?:your|my|to|it|them)\b)|yields?|profits?(?![- ]sharing)|gains|outperform\w*|roi|losses|risky)\b/gi],
      why: 'Mentions investment returns or losses. This wording did not match a specific pattern, but statements about results are where the Marketing Rule is strictest. Read it the way your compliance team would: is it fair, balanced and provable?',
      alt: 'If the sentence is about results, describe your process instead. If it is not, leave it and tell your compliance team why.' },
    { id: 'fact', short: 'fact to back up', cat: 'Fact to back up', sev: 'Verify', cite: '206(4)-1(a)(2)', fix: 'none', res: [
      /\b(?:we|i) (?:manage|oversee|advise on) (?:over |more than |nearly |about |roughly )?\$\d[\d,.]*\s?(?:k|m|mm|million|b|bn|billion)\b/gi,
      /\b(?:over |more than |nearly |almost )?\d[\d,]{1,6}\+? (?:clients|families|households|business owners|physicians|doctors|executives)\b/gi,
      /\bno hidden fees\b/gi,
      /\b(?:only|first) (?:advisor|adviser|firm|planner) (?:in|who|that)\b/gi]
      , why: 'A plain fact, which is fine if it is true today and your firm keeps proof on file. Numbers like assets and client counts go stale fast.',
      alt: 'Keep it if your compliance team has the proof on file, and use the same figure as your Form ADV.' }
  ];
  var SEV = { High: { w: 45, w2: 25, cls: 'bad', name: 'High', means: 'Usually stopped as written' }, Review: { w: 18, w2: 10, cls: 'mid', name: 'Review', means: 'Needs a compliance look' }, Verify: { w: 3, w2: 3, cls: 'vf', name: 'Verify', means: 'Fine if you can prove it' } };
  var NEG = /\b(?:not|no|never|don'?t|doesn'?t|do not|does not|can'?t|cannot|won'?t|will not|isn'?t|is not|aren'?t|without|nor|no one can|nobody can)\b[^.!?\n]{0,28}$/i;
  /* neg: 2 uses this narrower test: only a verb negation cancels ("we do not offer high returns"), not a bare "no". */
  var NEGV = /\b(?:not|never|don'?t|doesn'?t|do not|does not|can'?t|cannot|won'?t|will not|isn'?t|is not|aren'?t|nobody can|no one can|no (?:investment|strategy|product|fund|adviser|advisor) (?:is|can|has|offers))\b[^.!?\n]{0,28}$/i;
  var DISC_IDS = { perf: 1, guar: 1, prom: 1, hypo: 1, hiret: 1, pct: 1, lowrisk: 1, topic: 1 };
  var DISCLOSURE = /past performance (?:is|does|may)(?: not|n'?t)|not (?:a )?guarantee of future|no guarantee(?:s)? (?:of|that)|investing involves risk|may lose (?:value|money)/i;

  /* Sentences with their place in the text. A sentence ends at a line break or at . ! ? followed by a space, except after
     common abbreviations (Dr. Smith, e.g.) and inside numbers (14.5%). */
  function sentences(t) {
    var out = [], st = 0, i, c;
    for (i = 0; i < t.length; i++) {
      c = t[i];
      if (c === '\n') { push(i); st = i + 1; continue; }
      if (c === ']' && /^\s*\[REMOVED/.test(t.slice(st, i))) { push(i + 1); st = i + 1; continue; }
      if (/[.!?]/.test(c) && (i + 1 >= t.length || /\s/.test(t[i + 1]))) {
        if (c === '.' && /\b(?:dr|mr|mrs|ms|st|jr|sr|inc|co|vs|e\.g|i\.e|etc|u\.s)$/i.test(t.slice(st, i))) continue;
        while (i + 1 < t.length && /[.!?"”')\]]/.test(t[i + 1])) i++;
        push(i + 1); st = i + 1;
      }
    }
    push(t.length);
    function push(end) { var s = t.slice(st, end); if (s.trim()) { var lead = s.length - s.replace(/^\s+/, '').length; out.push({ a: st + lead, b: st + s.replace(/\s+$/, '').length, text: s.trim() }); } }
    return out;
  }
  function sentAt(list, at) { for (var i = 0; i < list.length; i++) if (at >= list[i].a && at < list[i].b) return list[i]; return null; }

  function scan(text, where) {
    var list = sentences(text), found = [];
    RULES.forEach(function (r) {
      r.res.forEach(function (re) {
        re.lastIndex = 0; var m;
        while ((m = re.exec(text))) {
          if (!m[0]) { re.lastIndex++; continue; }
          var phrase = m[0].replace(/\s+$/, ''), s = sentAt(list, m.index) || { a: 0, b: text.length, text: text };
          if (r.neg && (r.neg === 2 ? NEGV : NEG).test(text.slice(s.a, m.index))) continue;
          if (r.ctx && !r.ctx.test(s.text)) continue;
          if (r.not && r.not.test(s.text)) continue;
          if (r.pre && r.pre.test(text.slice(s.a, m.index))) continue;
          if (DISC_IDS[r.id] && DISCLOSURE.test(s.text)) continue;
          found.push({ phrase: phrase, at: m.index, end: m.index + phrase.length, where: where, r: r, sent: s });
        }
      });
    });
    /* One flag per stretch of text: where two rules hit the same words, keep the more serious one. */
    found.sort(function (p, q) { return p.at - q.at || (SEV[q.r.sev].w - SEV[p.r.sev].w); });
    var kept = [];
    found.forEach(function (f) {
      var clash = kept.filter(function (k) { return f.at < k.end && k.at < f.end; })[0];
      if (!clash) { kept.push(f); return; }
      if (SEV[f.r.sev].w > SEV[clash.r.sev].w) kept[kept.indexOf(clash)] = f;
    });
    return kept;
  }

  function clamp(v) { return Math.max(0, Math.min(100, Math.round(v))); }

  /* Flags for several pieces of text (subject and body, or headline and About), grouped: one flag per kind of issue per
     sentence, with the other words in that sentence kept in f.extra so they can still be highlighted. Then the score:
     start at 100. The first issue of a level costs the most (High 45, Review 18, Verify 3); another kind of issue at the
     same level costs less (25, 10, 3); the same kind again costs 4, twice at most. extraPenalty is added (email law).
     Any High line caps the score at 40 and any Review line at 74, so the number, the label and the verdict agree. */
  function check(parts, extraPenalty) {
    var all = [];
    parts.forEach(function (p) { if (p.text) all = all.concat(scan(p.text, p.where)); });
    all = all.filter(function (f) { return f.r.id !== 'topic' || !all.some(function (g) { return g !== f && g.r.id !== 'topic' && g.where === f.where && g.sent.a === f.sent.a; }); });
    var sevOrder = { High: 0, Review: 1, Verify: 2 }, flags = [], seen = {};
    all.forEach(function (f) {
      var k1 = f.where + '|' + f.r.cat + '|' + f.sent.a, k2 = f.where + '|' + f.r.cat + '|' + f.phrase.toLowerCase(), p = seen[k1] || seen[k2];
      if (p) { p.times++; p.extra.push(f); return; }
      f.times = 1; f.extra = []; seen[k1] = seen[k2] = f; flags.push(f);
    });
    flags = flags.slice(0, 15);
    var order = flags.slice().sort(function (p, q) { return sevOrder[p.r.sev] - sevOrder[q.r.sev] || (p.where === q.where ? p.at - q.at : 0); });
    flags.forEach(function (f) { f.n = order.indexOf(f) + 1; });
    var penalty = extraPenalty || 0, cats = {}, per = { High: 0, Review: 0, Verify: 0 };
    order.forEach(function (f) {
      var s = SEV[f.r.sev];
      if (!cats[f.r.cat]) { cats[f.r.cat] = 1; penalty += per[f.r.sev]++ ? s.w2 : s.w; }
      else if (cats[f.r.cat] < 3) { cats[f.r.cat]++; penalty += 4; }
    });
    var score = clamp(100 - penalty);
    if (per.High) score = Math.min(score, 40); else if (per.Review) score = Math.min(score, 74);
    return { flags: flags, order: order, score: score, level: score <= 40 ? 'High' : score <= 74 ? 'Moderate' : 'Low',
      high: flags.filter(function (f) { return f.r.sev === 'High'; }).length, rev: flags.filter(function (f) { return f.r.sev === 'Review'; }).length };
  }

  /* Shared display: the text with flagged words highlighted, and the flag cards. All user text is escaped. */
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function marked(text, flags, where) {
    var spans = [];
    flags.forEach(function (f) { if (f.where !== where) return; [f].concat(f.extra || []).forEach(function (g, k) { spans.push({ a: g.at, b: g.end, n: k ? 0 : f.n, cls: SEV[f.r.sev].cls }); }); });
    spans.sort(function (p, q) { return p.a - q.a; });
    var out = '', pos = 0;
    spans.forEach(function (s) { if (s.a < pos) return; out += esc(text.slice(pos, s.a)) + '<mark class="fl ' + s.cls + '">' + esc(text.slice(s.a, s.b)) + (s.n ? '<sup>' + s.n + '</sup>' : '') + '</mark>'; pos = s.b; });
    return out + esc(text.slice(pos));
  }
  function inSentence(f) {
    var s = f.sent.text, i = s.indexOf(f.phrase); if (i < 0) return esc(s);
    return esc(s.slice(0, i)) + '<mark class="fl ' + SEV[f.r.sev].cls + '">' + esc(f.phrase) + '</mark>' + esc(s.slice(i + f.phrase.length));
  }
  var LEGEND = '<div class="lm-legend"><span><i style="background:#f6c9c4"></i>High: usually stopped as written</span><span><i style="background:#f4dca8"></i>Review: needs a compliance look</span><span><i style="background:#d5dde8"></i>Verify: fine if you can prove it</span></div>';
  function cards(order, whereNote) {
    return '<div class="flags">' + order.map(function (f) {
      var s = SEV[f.r.sev];
      return '<div class="flag ' + s.cls + '"><div class="fh"><q><sup>' + f.n + '</sup> ' + esc(f.phrase) + '</q><span class="tag ' + s.cls + '">' + s.name + ' · ' + s.means.toLowerCase() + '</span></div>' +
        '<div class="fm">' + esc(f.r.cat) + ' · Rule ' + f.r.cite + (whereNote ? ' · in the ' + esc(f.where.toLowerCase()) : '') + (f.times > 1 ? ' · ' + f.times + ' times' : '') + '</div>' +
        '<p class="ctx">In: “' + inSentence(f) + '”</p><p><b>Why it matters:</b> ' + esc(f.r.why) + '</p><p class="try"><b>Try instead:</b> ' + esc(f.r.alt) + '</p></div>';
    }).join('') + '</div>';
  }
  w.MR = { RULES: RULES, SEV: SEV, sentences: sentences, sentAt: sentAt, scan: scan, check: check, marked: marked, inSentence: inSentence, cards: cards, LEGEND: LEGEND };
})(window);
