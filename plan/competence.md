# Competence: the dimensions of effective play (preliminary work)

Preliminary work for the mission (`method/docs/mission.md`, section 1): what the AI must be
competent at, and how each part is qualified and measured. The clusters and edges were agreed
with the user on 2026-12-06; the measurement part was discussed the same day. The mission text
itself is not yet rewritten.

Concepts joined by `=` are one concept that the sources name differently.

## Clusters

**Valuation: how any single choice is priced.**
- ends and scarce means (Robbins 1932)
- expected utility (von Neumann and Morgenstern 1944)
- opportunity cost (Wieser)
- discounting (Fisher 1930)
- risk and variance (Markowitz 1952), minimax regret (Savage 1951)
- uncertainty (Clausewitz, *On War* I.3; Knight 1921), including exogenous shocks: barbarians, animals, random events
- value of information = information as a good (Howard 1966; Arrow 1962). Information is worth what
  it changes in a player's decisions, and perfect information is the most any information can be
  worth (Howard). Once traded, it is an odd good: the seller keeps it, the buyer can pass it on at
  almost no cost, and the buyer cannot judge it before having it (Arrow). In the mod only techs and
  world maps can be traded, and unless brokering is switched off, a traded tech can be sold on from
  the next turn. Other information is never handed over. Whether a player would go to war, and
  against whom, shows in how an AI answers a request to declare war and in its power. Who trades
  with whom shows in the attitudes players hold toward each other. Espionage reveals the area around
  a city with its units, the city itself, current research and total power.
  - *Ideal in play:* information is sought where what it changes is worth more than it costs. A tech
    or map is sold knowing that it stays with the seller, can travel on, and cannot be judged in
    advance. Who would go to war, against whom, and who trades with whom is read every turn from
    these signals. One's own answers, trades and moves are chosen knowing what they reveal.
- belief state under partial observability (Kaelbling, Littman and Cassandra 1998)

**Accumulation: the economy over time.**
- factors of production: land, labour, capital (Smith, *Wealth of Nations* I)
- division of labour (*Wealth of Nations* I.1-3), comparative advantage (Ricardo 1817)
- capital accumulation and growth (*Wealth of Nations* II; Solow 1956)
- compounding = path dependence (David 1985). What a player produces is put back into production, so
  growth builds on growth and an early lead becomes a larger one later. Path dependence is what this
  does when there are rival courses. In David's account, each choice of one course makes the next
  choice more likely to fall the same way ("each stochastic decision in favor of QWERTY would raise
  the probability (but not guarantee) that the next selector would favor QWERTY", p. 335). Small,
  partly chance events near the beginning therefore have great leverage, and the course becomes
  "locked in". He names three things that lock it (p. 334): technical interrelatedness, where parts
  are worth something only together; economies of scale, where each user lowers the cost for the
  next; and quasi-irreversibility of investment, where what has been put in cannot be converted
  cheaply. Compounding gives early differences their weight, and path dependence settles early, and
  hard to undo, which differences get it.
  - *Ideal in play:* the early turns are valued by what they compound into, so an early lead is
    pressed and an early deficit is closed before it grows. The game's large commitments (where to
    found cities, which religion to adopt, which line of units to build the army on, which branch of
    research to follow, which civics to run) are made as commitments: each is chosen knowing what it
    will tie down, and early, while the choice is still cheap. A strong player makes them fit
    together, so that sites, buildings, resources, units and research reinforce one another and each
    further step along the course costs less, and follows that course rather than diluting it with
    half-measures in other directions. What has matured along it (a town grown from a cottage, a
    veteran army, the goodwill of co-religionists) is not thrown away for a small gain, and when a
    change of course is worth it, it is made at the moment it costs least. A rival's commitments are
    read the same way, as a course it cannot easily leave, and one plans against them: the army it
    will field, the research it will pursue, the friends and enemies its religion will make for it.
- productive and unproductive labour (*Wealth of Nations* II.3). "There is one sort of labour which
  adds to the value of the subject upon which it is bestowed: there is another which has no such
  effect." Productive labour fixes itself in something that lasts after the work is done;
  unproductive labour (servants, the sovereign, the army) is used up as it is performed: "His
  services generally perish in the very instant of their performance." Not "useless": the army may
  be necessary. The proportion between the two decides whether the stock of a nation grows.
  - *Ideal in play:* as much of the output as security allows goes into what lasts and compounds
    (population, improvements, buildings that pay back, techs); what is used up every turn (unit
    upkeep, maintenance, an army standing idle) is held to what is needed.
- labour regimes (*Wealth of Nations* III.2). The arrangement under which work is done (slave,
  sharecropper, free tenant) sets how much effort and improvement the worker puts in: "A person who
  can acquire no property, can have no other interest but to eat as much, and to labour as little as
  possible."
  - *Ideal in play:* the organisation of labour (in the mod, the labour civics are the candidate;
    open) is chosen by what it yields over the rest of the game, not only this turn.
- non-rival knowledge and spillovers (Romer 1990). A non-rival good is one whose use by one user in
  no way limits its use by another: an idea, once made, can be used everywhere at once and is not
  used up. Spillover: knowledge already found makes finding more cheaper, also for others than the
  one who found it.
  - *Ideal in play:* a tech is valued by its use across all cities for the rest of the game; giving a
    tech costs the giver nothing, so a tech trade is valued by what it does for the receiver
    relative to oneself; whom one is in contact with, and what they know, is part of what one's own
    research costs.
- creative destruction and obsolescence (Schumpeter 1942, ch. 7). The new "incessantly
  revolutionizes the economic structure from within, incessantly destroying the old one, incessantly
  creating a new one." What counts is not competition in price but competition from the new good or
  method, which strikes at the foundations of the old position; existing capital loses its value
  when the new arrives.
  - *Ideal in play:* investments are timed against what coming techs will outclass: no heavy
    production into units, buildings or a plan about to be made obsolete; the window where one has
    the new and a rival the old is used, and the same window against oneself is expected.
- innovation races (Loury 1979). Rivals spend to be first to one discovery; the first takes the
  whole prize and the others' spending is lost. Each one's chance of success over time rises with
  its spending, so how much is worth spending depends on what the rivals spend.
  - *Ideal in play:* a strong player recognises the prizes that go to the first and only to the
    first, such as a world wonder, a religion or a choice city site, and treats each as a race
    against particular rivals rather than as an ordinary build. How much to put into a race depends
    on who else is running and how far along they are, which can be read from their research, their
    production and what they have already built. Effort goes where the field is thin or one already
    leads, prizes that no one else is contesting are taken cheaply, and a race that is clearly being
    lost is abandoned early, before more is spent on it.
- arms races (Richardson 1960). Two sides arm in reaction to each other: each one's rate of arming
  rises with the other's arms (the threat), falls with the burden of its own arms (fatigue), and
  carries a standing grievance. With weak reactions and strong fatigue the race settles at a level;
  otherwise it escalates without limit. There is no finish line: it is a continuous mutual reaction
  of stocks, not a race to a prize.
  - *Ideal in play:* the military is sized to the threat actually faced; one's own arming is
    expected to provoke the rival's; a race the economy cannot sustain is avoided, and one the
    rival cannot sustain can be used against it.

**Force: the use of military power.**
- concentration (Jomini 1838; Lanchester 1916). Jomini's principle of war is to throw "the mass of
  an army, successively, upon the decisive points", and to "engage fractions of the hostile army with
  the bulk of one's forces". Lanchester puts it in equations. Where each side can aim at individuals
  in the whole of the other, each loses men at a rate proportional to the other's numbers. Two forces
  are then equal when the square of each one's numbers, multiplied by the fighting value of its
  units, is the same. A force that meets an equal enemy in two halves, one after the other, destroys
  it for a small part of what a single battle would cost. The square law holds only where fire can be
  concentrated on individuals. Where "man is opposed to man" in a series of duels, or fire is aimed
  at an area, strength is proportional to numbers times fighting value, and there is "no direct
  value in concentration, qua concentration". Even then the advantage returns when the last of a
  force are "attacked by more than their own number".
  - *Ideal in play:* superior force is brought to the point and time that decide (a city, the
    enemy's main stack, a crossing), and one's own forces are never fed in piecemeal. In the mod
    every attack is a single duel, so concentration pays through what carries from one duel to the
    next, not through numbers alone. The strong player computes from the odds of each matchup how
    many attackers it takes to break a stack, and brings that many within reach in the same turn. It
    attacks in the order that uses them best: collateral damage first, to wear the whole stack, then
    the attackers with the best odds against the weakened defenders, before the stack can heal or be
    reinforced. Its own units are not left where the enemy can take them one at a time, and battle
    is sought when the enemy is divided, so that each part can be destroyed before the others come
    to its aid.
- interior lines (Jomini 1838). A force between separated enemies, moving on the shorter lines inside,
  can shift between them faster than they can support each other, and beat them one after another;
  the side on exterior lines must coordinate converging forces. A matter of position and movement,
  which makes concentration possible; not concentration itself.
  - *Ideal in play:* between several enemies or fronts, the shorter internal paths (roads, rivers,
    one's own territory) are used to beat one before the others act; on exterior lines, attacks are
    timed so the enemy cannot shift.
- economy of force (Clausewitz III.14; the principles of war). Clausewitz: no part of the force is
  left idle. The principles of war: the least force that suffices goes to secondary efforts, so that
  the most can be concentrated on the main one; the risk elsewhere is accepted deliberately.
  - *Ideal in play:* secondary fronts and quiet cities get what holds them and no more; no units
    stand idle; risk is taken where it costs least.
- the defence as the stronger form (Clausewitz VI.1). The defence is the parrying of a blow; its
  feature is awaiting the blow. Its object, holding on, is easier than taking; time left unused works
  for the defender, and so do position and prepared ground. The defensive form is therefore
  "intrinsically stronger", but its object is negative: it is used only as long as weakness forces
  it and given up once strong enough for a positive aim. Even then it is no mere shield but "a
  shield made up of well-directed blows", and the switch to the counterattack is its best moment.
  - *Ideal in play:* the weaker side lets the enemy come and break on ground that favours it, then
    counterattacks at the right moment; the attacker expects to pay more than the defender and
    attacks only with enough superiority, or after removing the defender's advantages (siege).
- culminating point of the attack (Clausewitz VII.5) = loss-of-strength gradient (Boulding 1962). An
  attack wins through a present superiority of force, and that superiority wears down as the attack
  advances. Clausewitz lists the causes (VII.4): occupying the enemy's country, guarding the country
  behind to keep the lines of supply open, losses in action and to sickness, distance from depots and
  reinforcements, sieges, the relaxing of effort, and allies falling away. Most attacks therefore
  reach a point where "the forces remaining are just sufficient to maintain a defensive, and to wait
  for peace". Beyond it "the scale turns, there is a reaction; the violence of such a reaction is
  commonly much greater than the force of the blow" (VII.5). Boulding gives one of these causes,
  distance, a form of its own: the strength a power can bring to bear falls the further the target is
  from home, and forward positions reduce the loss (from secondary accounts; the book itself not
  read). The gradient is one of the reasons an attack culminates.
  - *Ideal in play:* an offensive is planned to stop with what it has taken before its superiority
    runs out, and goes no further than it can hold. What wears it down (distance from home, garrisons
    for what is taken, losses, sieges) is counted before it starts and watched while it runs. Forward
    bases are taken to flatten the gradient. An enemy offensive is allowed to run out and is answered
    once it has passed its culminating point. Which of these wearing forces the mod has, and how
    strong each is, depends on its rules (candidates: distance from one's own cities, healing in enemy
    territory, war weariness; open).
- base and lines of operation, decisive points (Jomini)
- tempo and the decision cycle (Boyd, OODA)
- deception (Sun Tzu, ch. 1)
- mobilisation
- sea power and blockade (Mahan 1890; Corbett 1911), air power (Douhet 1921)

**Bargaining: exchange and conflict between two players.**
- exchange and money (*Wealth of Nations* I.2, I.4)
- gains from trade (Ricardo)
- bargaining over a deal or over war and peace (Nash 1950; Rubinstein 1982; Fearon 1995)
- relative gains (Grieco 1988; Powell 1991). A player that works with another can count its gain in
  two ways: absolutely, by what it gets, or relatively, by how it does against the partner.
  Mearsheimer: states concerned about the balance of power "must be motivated primarily by relative
  gains concerns when considering cooperation"; it is "more important to make sure that it does
  better, or at least no worse, than the other state in any agreement", and fear of cheating adds a
  "special peril of defection" in the military realm, because weapons allow rapid shifts in the
  balance of power ("The False Promise of International Institutions", pp. 12-13). Grieco: a state
  may refuse, leave or limit an arrangement that would leave it better off, because the partner would
  gain more. Powell: whether a state weighs absolute or relative gains follows from the constraints it
  faces, above all whether force between the two is a real possibility; where it is not, the absolute
  gain decides (Grieco and Powell from the abstracts and secondary accounts).
  - *Ideal in play:* a deal (a tech, a resource, gold, open borders) is valued by what it gives
    oneself against what it gives the partner, and the partner's share counts for as much as the
    partner could turn it against oneself: a lot for a neighbour who may attack, little for a distant
    partner with no way to reach one, nothing where force between the two is not in question. What a
    partner gains may also pass on to a third player.
- the security dilemma (Jervis 1978): "many of the means by which a state tries to increase its
  security decrease the security of others" (p. 169). Two things set how strongly it works (pp.
  186-187): whether defensive weapons and policies can be told apart from offensive ones, and whether
  the offence or the defence has the advantage; where defence can be told apart and has the advantage,
  "it is possible for a state to make itself more secure without making others less secure". His
  ways of easing it (raise what mutual cooperation pays, lower the cost of being exploited, p. 171)
  assume players who want only security. Mearsheimer rejects the way out: intentions "cannot be
  empirically verified ... talk is cheap and leaders have been known to lie"; "the capabilities that
  states develop to defend themselves often have significant offensive potential"; past behaviour does
  not predict future behaviour ("The Gathering Storm", pp. 383-385). States have "incentives to
  misrepresent their own strength or weakness and to conceal their true aims" ("False Promise", p.
  10); each aims to gain power at its rivals' expense, and states cooperate to gang up on a third. A
  further strategy is to induce two rivals into a long war "so that they bleed each other white" while
  staying out ("bait and bleed", *The Tragedy of Great Power Politics*, pp. 153-155, from secondary
  accounts). In the mod, a war bought from an AI is remembered by its target against the buyer, and an
  AI's attitude has no term for another player's military strength.
  - *Ideal in play:* rivals are judged by their capabilities, not by their attitude or their words,
    which say nothing reliable about intentions; that holds for friends too. One's own aims and
    build-up are concealed, under pleasant relations where that helps. A rival's strength is spent
    against others where possible: by drawing it into a war with another rival, by prolonging a war it
    is already in, or by joining others against a third.
- trade dependence and sanctions (Hirschman 1945)
- deterrence and commitment (Schelling 1960)
- reciprocity and reputation (Axelrod 1984; Kreps and Wilson 1982)

**Coalitions and the system: relations among many players.**
- balance of power = balancing (Waltz 1979; Walt 1987) = buck-passing (Mearsheimer 2001)
- minimum winning coalition (Riker 1962) = alliances
- burden sharing and free riding (Olson and Zeckhauser 1966)
- abandonment and entrapment (Snyder 1984)
- hierarchy and vassalage (Lake 2009)
- voting and agenda setting (Arrow 1951; international regimes: Keohane 1984)
- attitude formation: soft power (Nye 1990), identity (Wendt 1999), shared religion, favourite civic

**Rules and domestic order: the player's own institutions and internal stability.**
- institutions as the rules of the game (North 1990)
- constitutional choice (Buchanan and Tullock 1962)
- complementarity of institutions (Hall and Soskice 2001)
- transition costs (North)
- legitimacy (Weber), relative deprivation (Gurr 1970)
- two-level games (Putnam 1988) = selectorate (Bueno de Mesquita et al. 2003) = war weariness
- the democratic peace (Doyle 1986)

**Direction: how the whole is steered.**
- grand strategy (Liddell Hart 1954; Kennedy 1991) = levels of war, operational art (Svechin 1927) = hierarchical planning (Erol, Hendler and Nau 1994)
- unity of command, mission command
- bounded rationality (Simon 1955)

**Space: distance and location, the bridge between Accumulation and Force.**
- location rent (von Thünen 1826), central places (Christaller 1933)
- the loss-of-strength gradient, shared with Force

## Edges

- Valuation → every concept: every decision is priced under ends, time, risk and information.
- Valuation (ends) → Direction: preferences select the objective.
- Direction → Accumulation, Force, Bargaining, Coalitions: direction allocates the means.
- Rules → Accumulation: labour and research parameters.
- Rules → Force: experience, unit support, mobilisation.
- Rules → Coalitions: attitude from favourite civics; the democratic peace.
- Rules → Direction: two-level games constrain strategy.
- Accumulation ↔ Force: accumulation builds the force and sets its unit quality; force captures, pillages or blockades accumulation.
- Accumulation → Bargaining: surplus and techs are traded; non-rival techs raise the relative-gains question.
- Bargaining ↔ Coalitions: deals and reputation build coalitions; gold buys a partner's war (`TRADE_WAR`).
- Force ↔ Coalitions: a leader who wins wars triggers balancing; allies fight alongside each other.
- Space → Accumulation, Force: one distance law governs maintenance and operations.
- Coalitions (soft power) → Space: culture flips tiles.

## Measurement

### Principles

1. **One unit of value.** The game fixes the exchange rates between yields: the commerce slider
   turns commerce into gold and research, hurrying turns gold into hammers, whipping turns
   population into hammers, the food box turns food into population. Any stock or flow can
   therefore be priced in hammer-equivalents at a player's current marginal rates (shadow
   prices: the value of one more unit of a constrained resource). Where the AI keeps its own
   price for something (its trade values, unit values, building values), its valuation error is
   its own price minus the shadow price.
2. **Time.** The discount rate is not a free parameter: it is the player's marginal return on
   investment, what the best available settler, cottage or library pays back per turn. Values
   are present values at that rate; tempo is turns to a milestone.
3. **Competence as regret.** Regret of a decision = value of the best feasible alternative minus
   value of the decision taken, in discounted hammer-equivalents (Savage). Regret adds up over
   decisions, so the gap with the expert is the AI's summed regret minus the human's summed
   regret, broken down by cluster. That is the quantitative meaning of progress on the mission.
4. **Three ways a quantity is obtained, in falling order of precision:**
   - *Read directly from the game state*: yields, odds, costs, counts. A ratio scale, many
     decisions, cheap.
   - *Computed as a counterfactual with the engine's own formulas*: the value of the decision not
     taken. Approximate; as good as the formula model.
   - *Inferred from indicators*: reputation, coherence of a strategy. Ordinal at best, few
     observations.
5. **Every measure has its dual,** or optimising it games it (Goodhart): "attacks at hopeless
   odds" is paired with "attacks at winning odds not taken". An AI that never attacks scores
   perfectly on the first and fails the second. These are the type I and type II errors of a
   decision.

### Valuation

| Concept | What it is in the game | What is measured, in which unit | How it is obtained |
|---|---|---|---|
| Ends and means | leader and civilization XML (flavours, war probabilities, attitudes) and the victory conditions enabled | whether the AI's allocation follows its stated ends consistently: a revealed-preference test (Samuelson; the generalized axiom of revealed preference) | computed as a counterfactual |
| Expected utility | each decision as probability of each outcome times its value | expected value of a decision, in hammer-equivalents | computed as a counterfactual |
| Opportunity cost | the best other use of the same hammers, turns or units | regret per decision, in hammer-equivalents | computed as a counterfactual |
| Discounting | the player's marginal return on investment | per cent per turn, from the growth of total output | read directly from the game state over turns |
| Risk and minimax regret | spread of combat outcomes; worst cases such as losing a city | variance of hammers lost; probability of losing a city | read directly from the game state and the combat odds |
| Uncertainty (Knight) | shocks and intentions that have no known probability | value left undefended when a shock arrives | inferred from indicators |
| Value of information | scouting, espionage, trading for maps | expected value of perfect information (the expected best value with the information minus the best expected value without it), against the hammers spent to get it | computed as a counterfactual |
| Belief state | what the AI holds about units and cities it cannot see | age of each belief in turns; difference between belief and the true state | read directly from the game state (the save holds both) |

### Accumulation

| Concept | What it is in the game | What is measured, in which unit | How it is obtained |
|---|---|---|---|
| Factors of production | tiles worked, citizens, improvements and buildings | yield per citizen, per worked tile, per unit of capital | read directly from the game state |
| Division of labour | cities specialised for production, commerce or great people | concentration of each yield across cities (Herfindahl index) | read directly from the game state |
| Capital accumulation and growth | improvements and buildings | growth rate of total output per turn; payback turns of each building | read directly from the game state over turns |
| Compounding | early investments raising later capacity | output at a later turn as a function of cities at an early turn; turns to fixed milestones | read directly from the game state over turns |
| Labour regimes | the army against the productive population | military share of hammers and of upkeep | read directly from the game state |
| Non-rival knowledge | techs known to others are cheaper and can be traded | research saved through trades and diffusion; techs gained by research against techs gained by trade | read directly from the game state |
| Obsolescence | outdated units, upgrades | strength of the army against the best units the player could field; gold spent on upgrades | read directly from the game state |
| Races | wonders, projects, first to a tech | hammers lost in races lost | read directly from the game state |

### Force

| Concept | What it is in the game | What is measured, in which unit | How it is obtained |
|---|---|---|---|
| Concentration, economy of force | force at the decisive point; idle units elsewhere | local force ratio at each battle (Lanchester: number squared times quality); share of the army engaged | read directly from the game state and the battle logs |
| Defence as the stronger form | fortification, terrain, city defence | defence modifier faced by each attack, in per cent | read directly from the combat odds |
| Culminating point = loss-of-strength gradient | supply, healing and reinforcement over distance | reinforcement turns against distance from base; offensives that stall | computed as a counterfactual |
| Lines of operation, decisive points | the choice of target relative to bases | target value per turn of distance; regret against the best available target | computed as a counterfactual |
| Tempo | reaction to a threat | turns from a threat becoming visible to the response | read directly from the game state over turns |
| Deception | how predictable the AI is | how well its next move can be predicted from the state | inferred from indicators |
| Mobilisation | switching the economy to war | change in military power per turn after a declaration of war | read directly from the game state over turns |
| Sea and air power, blockade | sea control, transports, trade cut off | sea tiles controlled; enemy trade income denied; success rate of landings | read directly from the game state |

### Bargaining

| Concept | What it is in the game | What is measured, in which unit | How it is obtained |
|---|---|---|---|
| Exchange and money | the trade screen | trade volume in hammer-equivalents | read directly from the game state, if trades are logged (open) |
| Gains from trade | the surplus in each deal | value received minus value given at shadow prices: who captures the surplus | computed as a counterfactual |
| Bargaining over deals, war and peace | peace terms, demands, tribute | the terms against the state of the battlefield | computed as a counterfactual |
| Relative gains = security dilemma | the AI refusing to trade with a leader | refusal rate against the partner's lead; techs the human obtains through chains of AI-to-AI trades (brokering) | computed as a counterfactual |
| Trade dependence and sanctions | imported resources, happiness and health | share of imports; output lost under an embargo | read directly from the game state |
| Deterrence and commitment | pacts and power that keep attackers away | attacks suffered, against power and pacts | inferred from indicators |
| Reciprocity and reputation | memory and attitude | attitude points per source; gift value per attitude point (how cheaply the human buys goodwill) | read directly from the game state |

### Coalitions and the system

| Concept | What it is in the game | What is measured, in which unit | How it is obtained |
|---|---|---|---|
| Balance of power | coalitions against the leader | probability of being attacked given a lead in power or score; share of AIs at war with the leader | read directly from the game state |
| Coalitions and alliances | joint wars | coalition power against target power; timing of entry | read directly from the game state |
| Burden sharing and free riding | contributions in a joint war | losses and units committed per ally; whether the human gets the AI to do its fighting | read directly from the game state and the battle logs |
| Abandonment and entrapment | wars entered through pacts | wars of negative value entered through a pact | computed as a counterfactual |
| Vassalage | vassals, capitulation | value extracted from vassals | read directly from the game state |
| Voting and agenda | United Nations, Apostolic Palace | resolutions won; the human's distance to a diplomatic victory | read directly from the game state |
| Attitude formation | shared religion, favourite civic, memories | attitude points per source; whether the AI pursues attitude as an instrument | read directly from the game state |

### Rules and domestic order

| Concept | What it is in the game | What is measured, in which unit | How it is obtained |
|---|---|---|---|
| Institutions | the civic set | regret: yields of the best civic set for the strategy against the set chosen | computed as a counterfactual |
| Constitutional choice | when to switch civics | each switch against its payback | computed as a counterfactual |
| Complementarity | civic with building with trait | the interaction terms in yields | computed as a counterfactual |
| Transition costs | anarchy | turns of anarchy times output per turn | read directly from the game state |
| Legitimacy | unhappiness, revolutions (when the option is on) | share of unhappy citizens | read directly from the game state |
| Two-level games = war weariness | war weariness unhappiness | weariness unhappiness per city; wars ended by weariness | read directly from the game state |
| Democratic peace | regime type and readiness for war | war rate by civic type | inferred from indicators (few observations) |

### Direction

| Concept | What it is in the game | What is measured, in which unit | How it is obtained |
|---|---|---|---|
| Grand strategy, levels of war | the AI's strategy flags and war plans | share of allocation consistent with its own declared strategy (coherence) | read directly from the game state, AI side only |
| Unity of command | units on a common plan | share of units acting in groups with a mission | read directly from the game state |
| Bounded rationality | the compute budget | turn time against decision quality (goal G4 against regret) | read directly from the turn telemetry |

### Space

| Concept | What it is in the game | What is measured, in which unit | How it is obtained |
|---|---|---|---|
| Location rent, central places | city sites | site value (yields in the city radius, overlap, distance); regret against the best site available | computed as a counterfactual |
| Loss-of-strength gradient | distance maintenance; operations | gold per turn per tile of distance; turns per tile | read directly from the game state and the formulas |

### Edges as transfer coefficients

| Edge | What is measured |
|---|---|
| Valuation → every concept | regret, the common unit |
| Valuation (ends) → Direction | consistency of revealed preference |
| Direction → Accumulation, Force, Bargaining, Coalitions | allocation shares against the declared strategy |
| Rules → Accumulation, Force, Coalitions, Direction | the civics' effect sizes (XML modifiers), weighted by what the player has |
| Accumulation → Force | military power per hammer |
| Force → Accumulation | return on war: (value captured + enemy value destroyed) / cost of the war |
| Accumulation → Bargaining | share of techs obtained by trade; research saved |
| Bargaining ↔ Coalitions | attitude points per deal; joint wars per attitude point |
| Force ↔ Coalitions | probability of being attacked given a lead |
| Space → Accumulation, Force | maintenance and reinforcement turns per tile |
| Coalitions → Space | tiles flipped per point of culture |

### Discussion

1. **Measurement effort runs opposite to importance.** The quantities read directly from the
   state concentrate in tactics (Force, parts of Accumulation): many decisions, high statistical
   power. The decisions most likely to decide games (compounding, brokering, coalitions, the
   coherence of a strategy) are few, need counterfactuals, or can only be inferred. This is the
   streetlight effect, and it is what happened in this project: the combat-odds tooling went
   deep while strategy stayed thin. Measurement is budgeted by importance, not by convenience.
2. **Statistical power.** Per-decision measures have power: in the battle logs of games 1-4 the
   share of AI attacks below 40 per cent odds is several times the human's, and the difference
   is clear in a two-proportion test (counts computed in the conversation of 2026-12-06; to be
   registered through `method/figlib.py` before they are cited). The comparison is confounded:
   nearly all AI attacks in the logs are against other AIs. Per-game measures (cities at a fixed
   turn) have five games and show nothing short of an enormous difference. Strategic measures
   therefore need counterfactual replays from states of the expert's games, not more games.
3. **Our own data blindness.** The AI's internals (beliefs, strategy flags, refused trades) are
   invisible in the user's logs. Measuring Bargaining, Coalitions and Direction needs logging in
   the DLL; until then the measurement is blind exactly where the AI may be.
4. **The expert is a reference, not the optimum.** Regret is measured against the engine's best
   feasible decision; the expert has regret too. The gap is the difference of regrets, so a
   cluster where both score badly is a weakness that self-play hides and the expert's logs do not
   show either.

## Open

- Completeness: map every enum the DLL declares, and every system RoM defines only in Python or
  XML, to at least one concept. Anything unmapped is a missing piece.
- The layer from game systems to concepts (each game system once, with the concepts it touches)
  is not written yet.
- Whether trades, refusals and the AI's strategy flags are logged anywhere today.
- The AI reads war plans, power and units in the fog straight from the game state
  (`plan/information.md`, section 5). Whether the ideal for the AI is set at what a human can learn
  or at what the AI reads directly is a decision for the user.
