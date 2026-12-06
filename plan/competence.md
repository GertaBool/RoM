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
- value of information = information as a good (Howard 1966; Arrow 1962)
- belief state under partial observability (Kaelbling, Littman and Cassandra 1998)

**Accumulation: the economy over time.**
- factors of production: land, labour, capital (Smith, *Wealth of Nations* I)
- division of labour (*Wealth of Nations* I.1-3), comparative advantage (Ricardo 1817)
- capital accumulation and growth (*Wealth of Nations* II; Solow 1956)
- compounding = path dependence (David 1985)
- labour regimes = productive and unproductive labour (*Wealth of Nations* II.3, III.2)
- non-rival knowledge and spillovers (Romer 1990)
- creative destruction and obsolescence (Schumpeter 1942)
- races: innovation races (Loury 1979) = arms races (Richardson 1960)

**Force: the use of military power.**
- concentration = interior lines = economy of force (Jomini 1838; Lanchester 1916; principles of war)
- the defence as the stronger form (Clausewitz VI.1)
- culminating point of the attack (Clausewitz VII.5) = loss-of-strength gradient (Boulding 1962)
- base and lines of operation, decisive points (Jomini)
- tempo and the decision cycle (Boyd, OODA)
- deception (Sun Tzu, ch. 1)
- mobilisation
- sea power and blockade (Mahan 1890; Corbett 1911), air power (Douhet 1921)

**Bargaining: exchange and conflict between two players.**
- exchange and money (*Wealth of Nations* I.2, I.4)
- gains from trade (Ricardo)
- bargaining over a deal or over war and peace (Nash 1950; Rubinstein 1982; Fearon 1995)
- relative gains (Grieco 1988; Powell 1991) = security dilemma (Jervis 1978)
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
