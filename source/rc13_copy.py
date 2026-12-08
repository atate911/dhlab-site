"""RC13 copy pass: a house voice for the public pages.

Goals (see internal/rc13-copy.md):
- read like a corporate marketing and design team wrote it: confident, plain, "we";
- vary sentence length and shape; retire the stock patterns ("X is not Y",
  "Two X can ... without ...", "does not establish", "Consider ...", "Suppose ...");
- work links into sentences instead of ending every section on a bare link;
- keep every fact, designation and date, and keep the deferral: the next answer is
  always one click away, and it never quite arrives.

Standards, memoranda and archive records keep their controlled register on purpose.
SECTIONS replace a page's section list and are applied before RC11 (so related-link
de-duplication sees the new inline links). DECKS are applied after RC12.
Headings that carry photographs or FAQ answer links are kept as they were.
"""

SECTIONS = {
# ---------------------------------------------------------------- Company
'organization': [
 ('Our work', "We work across systems architecture, technical development and applied integration. Most of what we do starts with something that already exists, and with a simple question: what has to change, and what has quietly been holding everything together? [See what we do](organization/capabilities)."),
 ('From the early web to the present', "Our founders wanted to know what people could do together once distance stopped getting in the way. That question travelled with us through five cities and eight disciplines, and it still shapes [how we work today](organization/history)."),
 ('HAVEN', "HAVEN, now in its fourth generation, is where that experience comes together. It grew out of the [Convergence Initiative](organization/convergence), and it has kept growing since."),
],
'organization/capabilities': [
 ('Systems architecture', "Change one component and the ones around it notice. Our architects map those dependencies first, so decisions about what can change are made with the whole system in view. The [HAVEN layers](technology/haven) show how we keep track."),
 ('Technical development', "Requirements, reference selection and acceptance each get their own stage. It keeps testing honest: a result only counts if it answers the requirement that prompted it. Here is [how the process runs](development)."),
 ('Applied integration', "If something already works, we start there. Our [retained infrastructure example](applications/infrastructure) shows the difference between a replacement that succeeds and a transition that does."),
 ('Choosing a starting point', "Four reference families, each built for a different kind of change. You can [compare them side by side](technology/configurations/compare), or let the [configuration assessment](technology/configurations/assess) point you in the right direction."),
],
'organization/history': [
 ('Established in 1998', "It started in Melbourne, Florida, with a small group of technologists who saw the early web as a way to work without borders. Over the next decade that group moved through Boston, Little Rock, Jacksonville and Portland, picking up perspectives from aviation, healthcare, emergency services, transportation, digital communications, imaging, education and AI along the way."),
 ('A turning point', "The [Convergence Initiative](organization/convergence) brought all of that experience into one development program. HAVEN followed in 2012. The fourth generation arrived in 2023, and there is more to the story in [our heritage](organization/heritage)."),
],
'organization/structure': [
 ('Systems Architecture · SA', "Systems Architecture defines the relationships the technology has to support. The team looks after the generalized framework and decides which distinctions hold across every configuration."),
 ('Technical Development · TD', "Technical Development turns those distinctions into arrangements that can be evaluated. That covers selecting reference configurations, building the evidence, and keeping requirements reconciled as they move."),
 ('Applied Integration · AI', "Applied Integration takes what has been developed into the environments it was meant for. What works well in one place sometimes needs a little more work in the next, and this team finds out where."),
 ('Supporting functions', "Behind the three domains, Technical Standards & Continuity keeps our conventions consistent and Configuration & Records Management keeps the records straight. The Office of Institutional Coordination handles anything that crosses domain lines. Where all of these responsibilities meet is set out in the [development framework](development)."),
 ('Who owns a relationship?', "It is a fair question. Two teams can each own their work completely and still find that nobody owns the way it fits together. Organizing our domains around stages of one shared process is our answer, and the handover points are described in [technical deliverables](development/deliverables)."),
],
'organization/principles': [
 ('Understand the relationship', "A faster component rarely makes a faster system on its own. More often it moves the bottleneck somewhere less visible. Our perspective on [component-level optimization](perspectives/local-optimization) works through the numbers."),
 ('Preserve intent', "Before anything is replaced, find out what it was there to do. The purpose can outlast the part, provided someone wrote it down."),
 ('Distinguish capability from value', "Capability only matters in the conditions where it can make a difference. That is why every configuration decision we make begins with the [application environment](applications/environments)."),
 ('Make change possible', "A railway can renew every rail and keep its route. Close one station and the route changes without a single rail being touched. Our [continuity model](technology/haven/scl) is built to tell those two situations apart."),
],
'organization/framework': [
 ('A position is not a procedure', "Procedures tell a team how to carry out an assessment. Institutional positions explain why the assessment is the right one. We keep them apart so that a procedure can improve without reopening the question behind it."),
 ('When positions change', "In 2019, two established positions were brought into a single framework, and neither was withdrawn completely. That is why some earlier references are still useful even though their procedures have been retired. The [2019 reconciliation](resources/archive/reconciliation) tells the full story."),
 ('Scope of a review', "Sometimes a rule written for every configuration turns out to matter for only one family. The words stay the same while the scope moves. Our [documentation precedence framework](resources/precedence) treats those as two separate decisions, which is usually where the conversation goes next."),
],
'organization/updates': [
 ('04 November 2026 · Architecture reference revised', "Revision 4.2 of the General Architecture Overview sharpens the link between configuration selection and application-facing realization."),
 ('17 August 2026 · Terminology register consolidated', "Selected domain-specific terms have moved into the general register. Their historical definitions are still available, kept separately."),
 ('23 March 2026 · RC-300 reference extended', "The adaptive family reference now separates changes in configuration from changes in the conditions it is used under."),
 ('12 December 2025 · Evaluation guidance', "Our [continuity assessment methodology](resources/continuity-methodology) gives teams one shared basis for reading comparisons across reference configurations."),
 ('Which reference is current?', "Revision 4.2 is the current overview. Older material still has its uses, and the [revision register](resources/revisions) shows which earlier documents are retired instructions and which are retained explanations."),
],
'organization/correspondence': [
 ('Finding the appropriate reference', "Our [organizational structure](organization/structure) sets out the three technical domains and what each one looks after. If your question is about a particular configuration, the family or variant designation will get you further than the name of an architectural layer."),
 ('Technical inquiries', "Questions about a published reference go fastest when the document identifier and revision are to hand. The [revision register](resources/revisions) lists what is current and what has been retained."),
 ('Start with the question, not the designation', "Thinking about a new use rather than an existing record? The [configuration assessment](technology/configurations/assess) is the best place to begin. For terminology, the [controlled register](resources/terminology) has the agreed definitions."),
],
'organization/convergence': [
 ('The early work', "For most of our early history, development followed the application in front of us. A question solved in one discipline could sit unnoticed next door. The Convergence Initiative changed that."),
 ('A common reference', "Two instruments can show the same number and be measuring different things. Two different readings can describe the same condition. A common reference is how you tell which is which, and it became the idea behind the [Relational Integration Core](technology/haven/ric)."),
 ('The transition', "The Initiative brought earlier work into one program without forcing it into one shape. Its completion was recorded on its own, separately from the questions it left open. Several of those came back during the [Architectural Reconciliation of 2019](resources/archive/reconciliation)."),
 ('What it means today', "Most systems hold years of good decisions that never made it into a specification. We begin with the arrangement that exists and the requirements it has to meet, and we leave replacement until it has earned its place. The [infrastructure example](applications/infrastructure) shows how that plays out."),
 ('From principle to application', "Today those principles live in four reference families, each tuned to different operating conditions. Same foundation, different answers. [Explore the families](technology/configurations)."),
],
# ---------------------------------------------------------------- Technology
'technology': [
 ('Architecture', "HAVEN uses five layers to keep the underlying environment, its relationships, their continuity and their application in view at the same time. [See how the layers fit together](technology/haven)."),
 ('Reference families', "RC-100, RC-200, RC-300 and RC-400 are each designed for a different set of operating conditions, and the [side-by-side comparison](technology/configurations/compare) is the quickest way to find yours."),
 ('Current documentation', "Revision 4.2 of the [General Architecture Overview](resources/architecture-reference) is the definitive account of the current generation."),
],
'technology/haven': [
 ('What must survive a change?', "Picture a bridge being rebuilt while traffic keeps moving. The structure is new, and the route is exactly where it was. Now picture the old bridge left standing with one end closed: nothing has been rebuilt, yet its purpose has changed completely. HAVEN is designed to tell those two kinds of change apart."),
 ('Separate the parts from their relationships', "The [Relational Integration Core](technology/haven/ric) keeps relationships on their own record, apart from the elements that carry them. Replace an element and its relationships stay described. Whether they survive the replacement is a question for the next layer."),
 ('Decide what needs to remain', "The [Systems Continuity Layer](technology/haven/scl) asks what a comparison has to preserve: structure, relationships, representation or significance in use. A change can pass on one count and fail on another, which is why one assessment rarely tells the whole story of a transition."),
 ('Account for the conditions of use', "Sometimes nothing changes and it still stops working, because the requirements moved. The [Adaptive Realization Layer](technology/haven/arl) separates changes to the arrangement from changes to the circumstances that made it useful."),
 ('How the layers work together', "Here is where it gets interesting. Replace an element just as the requirements change, and three decisions arrive at once: which relationships carry forward, which of them survived, and which still matter. The [RC-300 family](technology/configurations/rc-300) handles all three, and its variants differ in which decisions can be taken separately."),
 ('What changes from one configuration to another?', "Five layers, but not five boxes to install. One change might touch several layers, or only how one of them is described. Our [configuration transition reference](development/transition-reference) follows a single replacement through the model, and the full notation lives in the [General Architecture Overview](resources/architecture-reference)."),
],
'technology/at-a-glance': [
 ('A useful distinction', "Move a piece of equipment to another room and its location changes, but it is still the same equipment. If the room number is part of its identifier, though, every record that uses that identifier suddenly needs attention. HAVEN keeps the relationship and the way it is recorded on separate footings."),
 ('The architecture', "Five layers cover the underlying environment, relationships, continuity, adaptation and application. The [layered model](technology/haven) walks through each one."),
 ('Reference selection', "RC-100 is the direct reference for limited change. RC-200 extends integration, RC-300 handles adaptive conditions, and RC-400 covers generalized contexts. [Compare the families](technology/configurations/compare), or start with the [equipment example](applications/in-practice) if you prefer a story to a table."),
],
'technology/configurations': [
 ('Start with what needs to change', "The four families aren't small, medium, large and extra large. Each answers a different question. RC-100 keeps the reference direct, RC-200 extends a boundary that already exists, RC-300 separates changes to the arrangement from changes to its use, and RC-400 works across contexts that are characterized independently."),
 ('Do you need more flexibility?', "Maybe less than you think. A configuration built for constant change brings work that a stable arrangement never needed. The [side-by-side comparison](technology/configurations/compare) shows what kind of variability each family supports, and the [environment assessment](technology/configurations/assess) helps if you are not sure yet."),
],
'technology/interoperability': [
 ('Connected is not the same as useful', "Two systems can exchange a number perfectly and still mean different things by it. Send 20 degrees Celsius to a system that reads Fahrenheit and the connection works while the result doesn't. Our [perspective on compatibility](perspectives/compatibility) unpacks the example."),
 ('Four things to check', "Can the elements connect? Do they share a representation? Do they read the relationship the same way? And is that relationship still useful under today's conditions? In order, those are structural, representational, relational and contextual interoperability."),
 ('Where the interface belongs', "An interface designation records what a boundary does, not what it looks like. IF-S faces the substrate and IF-R is relational. IF-C is associated with continuity, IF-A faces the application, and IF-X spans contexts that are characterized separately. The [boundary designation standard](resources/standards/210) covers how each is identified."),
 ('Translation at the boundary', "When a sender reports Fahrenheit and a receiver needs Celsius, the translation can live at the interface so neither side has to change its own convention. Where that translation gets recorded is a matter for the same [boundary standard](resources/standards/210)."),
],
'technology/roadmap': [
 ('The current foundation', "Generation 04 lets us describe integration, continuity and realization separately for the first time. The question now is less about adding layers and more about which relationships between the existing ones deserve a representation of their own."),
 ('Near-term development', "In the near term, our work in the RC-300 family focuses on cases where a configuration and its context change together. The [RC-320 specification](technology/configurations/variant-320) is the current reference."),
 ('Longer-term direction', "Further out, we will keep separating changes to the common model from changes to the reference families built on it. Not every step forward needs a new generation, and the [revision register](resources/revisions) shows how we have drawn that line so far."),
],
'technology/limitations': [
 ('Limits of abstraction', "If what makes a relationship significant exists only in a particular substrate, no amount of architecture will preserve it. Abstraction is good at removing incidental constraints. It cannot remove a dependency simply by leaving it out of the picture."),
 ('Limits of comparison', "A continuity finding covers the characteristics that were assessed, and only those. This matters most when two configurations describe different things in different amounts of detail, which is exactly what the [relational equivalence standard](resources/standards/310) was written for."),
 ('Limits of adaptation', "Adaptable is a long way from universal. A change in context can call a configuration into question even when nothing about it has changed. In the RC-300 family, how that plays out depends on the [realization pathway](technology/haven/arl)."),
 ('Operational boundaries', "A generalized architecture comes without a universal operating envelope. The limits that apply come from the pairing of a reference with its environment, and the [environment classification](applications/environments) is where we start working them out."),
 ('Generality has a boundary', "A model that ignores what a component is made of can't tell you how strong it is. That's fine, provided strength was never the question. [RC-440](technology/configurations/variant-440) is the most generalized case, and [technical completion](perspectives/technical-completion) explains how limits like these feed into acceptance."),
],
'technology/configurations/rc-100': [
 ('The design rationale', "In a stable environment, extra layers can add more dependencies than they take away. RC-100 keeps a direct foundation under the relationships that matter, and nothing more."),
 ('Selecting a reference', "[RC-110](technology/configurations/variant-110) is the primary reference. [RC-120](technology/configurations/variant-120) adds room for a supplementary representation when something needs to be described separately."),
 ('When a second description helps', "A direct reference often runs perfectly well and only shows its limits later, when someone needs to compare it with what comes next. That is the moment for RC-120. Until then, RC-110 is the simpler place to stand."),
],
'technology/configurations/rc-200': [
 ('The design rationale', "Plenty of arrangements are still valuable long after their boundary stops fitting everything they need to support. RC-200 gives you a way to extend that boundary instead of starting again."),
 ('Selecting a reference', "[RC-220](technology/configurations/variant-220) comes into its own where environments are maintained independently. For the decisions that come up along the way, see the [infrastructure application note](applications/infrastructure)."),
 ('What does the extension inherit?', "Every new participant can bring a new dependency for everything already attached. Record the original boundary first, then describe the extension. In [AN-046](applications/infrastructure), the dependencies that were kept turn out to matter more than anything that was added."),
],
'technology/configurations/rc-300': [
 ('The design rationale', "Requirements move during development. What suited the arrangement yesterday might not suit it tomorrow. RC-300 keeps changes to the arrangement and changes to its conditions of use on separate tracks."),
 ('Selecting a reference', "[RC-310](technology/configurations/variant-310) and [RC-320](technology/configurations/variant-320) differ in which of those changes they represent. [RC-340](technology/configurations/variant-340) takes the approach further, to overlapping continuity requirements."),
 ('Change the test, or change the arrangement?', "A requirement can get tougher while the thing being tested stays exactly the same. That calls for a different kind of comparison than swapping out an element, and it is the reason the [RC-310 and RC-320 distinction](technology/configurations/variant-320) sits at the heart of this family."),
],
'technology/configurations/rc-400': [
 ('The design rationale', "Some arrangements earn their place in several environments, each for its own reasons. RC-400 describes the relationships that hold across those environments, without pretending they share every requirement."),
 ('Selecting a reference', "[RC-410](technology/configurations/variant-410) is the generalized reference. [RC-420](technology/configurations/variant-420) adds relationships between contexts, and [RC-440](technology/configurations/variant-440) looks at independence from any single context's way of describing things."),
 ('Agreement across contexts', "Organizations agree on identifiers all the time and still use the identified thing differently. A common reference secures the first kind of agreement. The second is a longer conversation, and [STD-310](resources/standards/310) records how far the equivalence extends."),
],
# ---------------------------------------------------------------- Applications
'applications': [
 ('Independent records', "Two teams, two sets of identifiers, the same equipment. It happens everywhere, and our [equipment example](applications/in-practice) starts there."),
 ('Existing infrastructure', "A replacement can pass its own specification and still break something two systems away. The [retained infrastructure scenario](applications/infrastructure) shows how to see it coming."),
 ('Changing conditions', "What was right at one operating rate can be wrong at another, without a single part changing. See how [adaptive environments](applications/adaptive) handle it."),
 ('Distributed work', "Agreeing on a message format is the easy part. Agreeing on what the message means takes longer, and that is where [distributed environments](applications/distributed) come in."),
],
'applications/in-practice': [
 ('A common operational problem', "Two teams each keep a list of equipment. One tracks it by serial number, the other by where it is used. Both lists are right. Merge them, though, and you still won't know which records describe the same object, or whose job it is to settle a disagreement. Neither team is short of information. The trouble is the relationship between the information and the things it describes."),
 ('The architectural distinction', "An identifier, a physical object and the setting it is used in are three different things. In HAVEN that idea underpins the [Relational Integration Core](technology/haven/ric), which lets relationships be described independently of however the elements happen to be represented."),
 ('What must be preserved?', "Say one team renumbers its locations. Nothing has moved, but a system that treats the location code as the equipment's identity will see a replacement. A system that keeps identity and location apart carries the relationship through untouched. It's one small example of [continuity](technology/haven/scl) at work, and it's an illustration rather than a product."),
 ('Where else does the problem occur?', "Almost everywhere. A flight number can change while the aircraft stays the same, and a patient can move wards and still be the same patient. The record changes and the thing it describes does not. Sharing how the relationship is treated doesn't mean sharing an application, as the [reference environments](applications/environments) show."),
 ('Choosing a starting point', "The [configuration assessment](technology/configurations/assess) weighs how much variability you expect against how much continuity you need, and it suggests a reference family before anyone worries about realization. Curious what comes out the other end? Here is [what a development output looks like](development/deliverables)."),
],
'applications/environments': [
 ('Two kinds of change', "Rearrange a network's connections and keep its purpose fixed: that is one kind of change. Keep the connections and change the requirements: that is another, and it calls for a different response. We call the first structural variability and the second contextual variability."),
 ('Choosing an environment class', "The matrix rates each dimension as limited or extended. Limited still allows for change, as long as the existing reference can describe it. The [classification standard](resources/standards/410) has the full assignment procedure."),
 ('When the class changes', "An OE-B environment can become OE-D without gaining a single element, simply because its conditions of use start to vary. That rarely means a new configuration straight away. The [RC-310](technology/configurations/variant-310) and [RC-320](technology/configurations/variant-320) selection principles explain why."),
 ('What if one dimension is unknown?', "That is what OE-X is for. It records that an environment can't yet be placed in one of the four ordinary classes, and it isn't a fifth, more flexible level. The [assessment](technology/configurations/assess) keeps the uncertainty on record and doesn't guess."),
],
'applications/distributed': [
 ('Configuration brief', "Three independently maintained environments need to take part in one arrangement. Two share a representation and the third doesn't. Making all three adopt the same representation would fix one integration problem by creating a brand-new dependency."),
 ('A smaller common boundary', "So the third environment stays independent. We define only the relationships that have to cross its boundary, and record which of its internal changes the other two need to know about. That approach is the basis of the [RC-220 reference](technology/configurations/variant-220)."),
 ('Acceptance considerations', "A clean exchange proves the messages arrived. It doesn't prove both sides read them the same way, so test the shared meaning along with the interface. [Compatibility Is Not Interoperability](perspectives/compatibility) explains the difference."),
 ('Who maintains the common record?', "Everyone agrees at handover. The harder question is who keeps the agreement current once one environment is updated and the other isn't. The [integration lifecycle](development/integration) separates a relationship that has been recorded from one that is actively maintained."),
],
'applications/adaptive': [
 ('Configuration brief', "An arrangement was built for one set of requirements. A new set changes which of its relationships matter. Does the arrangement need to change, or can what it already does be put to work differently?"),
 ('Separate the changes', "Record the original arrangement and the new requirements on their own. If the arrangement changes too, compare its old and new relationships against one common criterion. It's the simplest way to stop a change in the test being mistaken for a change in the system."),
 ('Configuration selection', "When the arrangement holds steady, [RC-310](technology/configurations/variant-310) is a good place to start. When both dimensions are moving, [RC-320](technology/configurations/variant-320) is the better fit. The difference shows most during the transition itself."),
 ('What the first assessment establishes', "E1 means the relevant characteristics are on record. It doesn't mean anything has passed yet. You can know a new deadline long before you know how you'll meet it, and the [continuity assessment methodology](resources/continuity-methodology) sets out the evidence that comes next."),
],
'applications/infrastructure': [
 ('Keep the useful parts', "Swapping out a component is usually easier than swapping out everything that has grown to depend on it. That's why we inventory dependencies before equipment. The dependencies tell you more about a transition."),
 ('Run the references in parallel', "Describe what you're keeping and what you're moving to as two separate arrangements. Then pick out the relationships you'll need only during migration, and the ones that have to make it through. The [transition reference](development/transition-reference) shows the method."),
 ('What should survive?', "An unchanged interface can hide a change in behaviour, and a redesigned one can carry its meaning through intact. Keeping the interface and keeping the behaviour are different goals, as [the system and its representation](perspectives/system-model) explores."),
 ('Where does the old environment end?', "If the dependencies you're keeping belong to the extension, start with [RC-200](technology/configurations/rc-200). If the old environment deserves its own description, look at [RC-400](technology/configurations/rc-400). The age of the installation doesn't settle it. The relationships the transition has to preserve do."),
],
# ---------------------------------------------------------------- Development
'development': [
 ('Before design', "Every requirement describes a result someone wants. We start by asking what has to be true for that result to be useful, and our [engineering methodology](development/methodology) takes it from there."),
 ('Testing', "Passing a test is reassuring, but it can't tell you whether you asked the right question. That's the job of [validation](development/validation)."),
 ('Handover', "An approved drawing and an arrangement accepted for use are two different deliverables, delivered at two different moments. [Technical deliverables](development/deliverables) explains both."),
],
'development/methodology': [
 ('Start with the requirement', "Requirements arrive from different directions. Some are known before work begins, some are derived from other requirements, some surface during integration, and some come with the operating context. We record them as RQ-A, RQ-D, RQ-E and RQ-C, because where a requirement came from affects what else moves when it does."),
 ('Establish the evidence', "Evidence moves through checkpoints: uncharacterized (E0), characterized (E1), assessed (E2), reconciled (E3) and established (E4), with ER for anything under reconsideration. They describe the state of the evidence. Reading them as percentages of completion is the most common mistake."),
 ('From evidence to acceptance', "A good test result is only useful if it addresses the right requirement. Our [validation framework](development/validation) makes that link, and the [maturity classification](development/maturity) shows how far each part of the work has come."),
 ('A requirement discovered during development', "Testing sometimes reveals that two participants read the same message differently. If the need for a shared reading was always there, it's emergent. If new operating conditions brought it in, it's contextual. The [telemetry example](perspectives/compatibility) makes the difference practical."),
],
'development/integration': [
 ('Establish, then preserve', "Connecting two elements happens once. Keeping their relationship healthy goes on for as long as both are in service. Our integration lifecycle runs from initiation through representation, establishment and reconciliation to maintenance (IL-1 to IL-5), with IL-0 marking the point before it all begins."),
 ('A practical distinction', "A replacement can leave the original connection in place and still change the behaviour that made it worth having. The [configuration transition reference](development/transition-reference) walks through an example, and the [continuity layer](technology/haven/scl) helps decide what has to be kept."),
 ('The next stage', "A working connection tells you the participants can talk. Whether they can use the connection as intended is a decision for [validation](development/validation), not something the integration record can settle alone."),
 ('A useful handover', "If both participants can change a shared identifier, who has the final word when their records disagree? Agree on that before calling a relationship maintained. [Technical deliverables](development/deliverables) covers the difference between handover and acceptance into use."),
],
'development/deliverables': [
 ('From development to delivery', "A good deliverable can be assessed without redoing the work behind it. At the architectural stage, that means a record of the relationships to keep. At configuration level, it means an arrangement that expresses them. One architectural deliverable can support several configurations."),
 ('What acceptance establishes', "A deliverable can meet today's requirements well before anyone knows the conditions it will eventually operate in. You can check a drawing for completeness long before anything is built from it. The [maturity framework](development/maturity) separates these stages so that each kind of progress is judged on its own terms."),
 ('Delivery into an existing environment', "Accepting an output and accepting its integration are separate decisions, and the second gets harder when the receiving environment is already established. The [infrastructure application note](applications/infrastructure) shows why."),
 ('When a difference is the result', "Here's a counterintuitive one: a replacement can fail an equivalence test and pass acceptance for exactly the same reason. The [worked configuration transition](development/transition-reference) explains how."),
 ('What is accepted at handover?', "An architectural record can be accepted before a configuration is chosen, and a configuration can be accepted before its use is settled. Which of these is enough depends on the receiving environment. The [generalized reference configuration](resources/configuration-reference) sets out the distinctions we use."),
],
'development/configuration': [
 ('The reference is not the arrangement', "A configuration record separates the reference used during development from the arrangement that results. Two arrangements can share a reference and still differ in the details."),
 ('Recording a change', "Changes are classified by what they touch: representation (CH-1), configuration (CH-2), relationships (CH-3) and context (CH-4), with CH-X for anything not yet characterized. A change that crosses those lines gets more than one classification."),
 ('Interpreting earlier records', "A revision can rewrite the description and leave the arrangement alone. The [revision register](resources/revisions) records what kind of change each revision made, and the [historical terminology supplement](resources/archive/terminology-history) helps with older descriptions that need reading on their own terms."),
 ('One record or two?', "Correcting a drawing doesn't change what it describes. Replacing a component can change the arrangement without touching anything relevant on the drawing. The [transition example](development/transition-reference) shows how to keep the two decisions apart."),
],
'development/maturity': [
 ('Three different questions', "Is the architecture defined? Has a particular arrangement been established? Has it proven itself in the environment it was meant for? At any given moment, those three questions can have three different answers."),
 ('The maturity scale', "RMC-0 to RMC-7 run through antecedent, formulated, defined, integrated, configured, evaluated, realized and sustained. A designation such as RMC[6:4:2] keeps architectural, configuration and realization maturity side by side, because averaging them would produce a number that means nothing."),
 ('Using the assessment', "Use the tool above to set each dimension independently. The result describes where development stands today. It won't predict a completion date, and the reason is explained in [technical completion](perspectives/technical-completion)."),
 ('Reading an uneven profile', "RMC[6:4:2] describes three stages at once, and it doesn't average out to four. The architecture may need no more work even while the intended use is just getting started. Our [technical completion perspective](perspectives/technical-completion) explains why progress and acceptance are separate calls."),
],
# ---------------------------------------------------------------- Resources and perspectives
'resources': [
 ('Start here', "New to HAVEN? [HAVEN at a glance](technology/at-a-glance) is the friendliest introduction. When you need the controlled material, go to the [architecture reference](resources/architecture-reference) and the [revision register](resources/revisions)."),
],
'perspectives': [
 ('Selected reading', "What does a test actually prove? When does a second backup become a liability? Our engineers take familiar problems and look at them from the system's point of view."),
],
}

# Spec pages: the closing note on each variant used to read "Further interpretation: ... See the X."
VARIANT_NOTES = {
 'technology/configurations/variant-110': ('Before you add a second description', "Assess the foundation first. The [foundational substrate](technology/haven/substrate) explains what to look for before a supplementary representation earns its place."),
 'technology/configurations/variant-120': ('Still a foundational reference', "The extra representation stays inside the foundational family, and the [RC-100 overview](technology/configurations/rc-100) shows how the two variants divide the work."),
 'technology/configurations/variant-210': ('How far should the extension go?', "As far as the dependencies that need to survive it. The [infrastructure application note](applications/infrastructure) works through an example."),
 'technology/configurations/variant-220': ('Keeping the shared record', "The common relationship record can be maintained apart from the participants themselves, an idea that comes straight from the [integration core](technology/haven/ric)."),
 'technology/configurations/variant-240': ('Before combining foundations', "Compare the [foundational substrate](technology/haven/substrate) classifications first, then establish the combined boundary."),
 'technology/configurations/variant-310': ('Where this fits', "The conditions of use can move while the arrangement underneath stays put. The [adaptive application note](applications/adaptive) shows RC-310 doing exactly that."),
 'technology/configurations/variant-320': ('Working with RC-320', "Our [adaptive environments note](applications/adaptive) puts this distinction into practice, and [relational equivalence](resources/standards/310) supplies the basis for comparison."),
 'technology/configurations/variant-340': ('One arrangement, several criteria', "Separate assessments can apply different criteria to the same arrangement, and the [evaluation framework](development/validation) shows how to keep them straight."),
 'technology/configurations/variant-410': ('About OE-X', "The [operational context standard](resources/standards/410) explains the OE-X designation and when to use it."),
 'technology/configurations/variant-420': ('After the relationship is established', "The [integration lifecycle](development/integration) picks up where establishment ends, with how a relationship is used and maintained."),
 'technology/configurations/variant-440': ('Putting the reference to work', "Even a common reference needs reading in context, and the [generalized configuration reference](resources/configuration-reference) is the place to start."),
}

# FAQ answers that read stiffly. Headings are kept, because answer links are keyed to them.
FAQ = {
 'What is Data Haven Labs?': "We're a technology development organization, founded in Melbourne, Florida, in 1998. Our work brings systems architecture, technical development and applied integration into one framework. [What we do](organization/capabilities) covers the three areas, and [our story](organization/history) explains how they came together.",
 'Is HAVEN hardware or software?': "It can be either, or both. Physical and logical elements can both take part in HAVEN. The difference starts to matter when a configuration is realized, rather than when its relationships are first defined, and the [foundational substrate](technology/haven/substrate) shows where it enters the architecture.",
 'What are the practical applications?': "HAVEN is at its best where an existing environment has to take on change without losing what it already does well. Our application notes cover extension, migration and adaptation.",
 'How can the organizational scope be summarized?': "In a sentence: three technical domains, covering the definition, development and application of capability. The [organizational structure](organization/structure) has the detail.",
 'Can I see a worked example of an application?': "Absolutely. [HAVEN in practice](applications/in-practice) starts with two teams keeping different equipment records. For something more technical, AN-052 follows a replacement all the way through continuity and acceptance.",
 'Which document should I read first?': "For the architecture, start with DHLAB-AR-001, revision 4.2. If you want the short version, [HAVEN at a glance](technology/at-a-glance) gets you there faster. Already know your family designation? The configuration register is the quickest route.",
 'What performance metrics are available?': "Any metric worth using says what it measures and under which conditions. A jump in local throughput, for instance, can leave total throughput exactly where it was. [Component-level optimization](perspectives/local-optimization) and the [evaluation methodology](development/validation) go deeper.",
 'Where can I find a simplified overview?': "[HAVEN at a glance](technology/at-a-glance) introduces the five layers and four reference families without the controlled terminology. If you're wondering what a shorter description leaves out, our [position on simplification](perspectives/simplification) has the answer.",
}

# Heritage: a lighter touch. Its periodic indirection is part of the house style, but
# the longest passages are trimmed and varied.
HERITAGE = {
 'Boston, Massachusetts': "Boston opened America's first subway in 1897 and later became home to one of the country's earliest technology corridors, along Route 128. It was here that Data Haven Labs began to look again at what its earlier work really meant. New intellectual traditions met established ones, and the questions that came out of that meeting shaped development long after the New England years. Some of the most important results of the period, it turned out, could have happened anywhere.",
 'Jacksonville, Florida': "The St. Johns River flows about 310 miles north through Florida before reaching the Atlantic near Jacksonville, dropping only around 30 feet along the way. Coming back to Florida felt like progress. The organization was closer to where it began, and it was looking at familiar problems from somewhere quite different. Areas of work that had grown up separately started to make more sense side by side, and several ideas from this period found new significance in the [Convergence Initiative](organization/convergence).",
 'When knowledge becomes capability': "One of the biggest moments in our history wasn't a new technology. It was a new way of seeing the technologies we already had. Years of independent development had built up a remarkable breadth of knowledge, but much of it was still tied to the applications where it first proved useful. Something developed for one environment could matter enormously in another without anyone noticing.\n\nHow much more could we do if everything we had learned could inform everything we were capable of doing?\n\nAnswering that took more than collaboration. It meant understanding what our areas of work had in common, what set them apart, and which of those differences still mattered outside their original settings.",
 'The Convergence Initiative': "Few things in our history have shaped us as lastingly as the Convergence Initiative. Its real significance lies less in why it began than in how completely it changed where we were heading. Bringing information together didn't automatically create a shared understanding of it. Bringing technologies together didn't automatically connect their capabilities. The aim was never to replace what we had built. It was to change what we could build with it.",
 'A single source of possibility': "Artificial intelligence didn't change our direction. It changed how far we could take it. The challenge in modern technology is no longer simply having information, or even processing it. More and more, the opportunity is in connecting information, knowledge and capability so that together they achieve what none could alone. A single source of truth doesn't have to mean a single source of information. It means a common basis for understanding what that information means.",
 'The next chapter': "The first generation of HAVEN appeared fourteen years after we were founded, and the fourth arrived twenty-five years after it. Along the way we have come to understand technical knowledge differently, and the [Convergence Initiative](organization/convergence) remains a big part of that story.\n\nA lot has changed since 1998, Data Haven Labs included. The conviction that started it all hasn't.",
}

DECKS = {
 'organization': "Independent technology development since 1998, from Melbourne, Florida.",
 'organization/history': "How a small team in Melbourne, Florida, became the home of HAVEN.",
 'organization/structure': "Three technical domains, one shared process.",
 'organization/principles': "The four ideas behind every decision we make.",
 'organization/updates': "News from across the organization and the architecture.",
 'organization/correspondence': "How to find the right reference, quickly.",
 'organization/capabilities': "Three areas of development, one common architecture.",
 'technology': "HAVEN generation 04: the architecture, the reference families and the documents behind them.",
 'technology/haven': "The fourth-generation architecture at the heart of our work.",
 'technology/configurations': "Four reference families. Find the one that fits your starting point.",
 'technology/roadmap': "Where the fourth-generation architecture goes next.",
 'technology/limitations': "What Generation 04 can do, and where it stops.",
 'applications': "Engineering scenarios from a range of operating environments.",
 'applications/in-practice': "A familiar problem, seen through an architectural lens.",
 'applications/environments': "Two dimensions of change, four classes, and one for when you can't yet tell.",
 'development': "From requirements and design to evaluation and acceptance.",
 'development/integration': "Relationships built to stay useful long after go-live.",
 'development/deliverables': "What gets accepted, when, and what that acceptance means.",
 'development/maturity': "Track progress without mixing up design, configuration and use.",
 'perspectives': "Short essays on systems, information and engineering practice.",
 'resources': "References, standards, tools and records, all in one place.",
}


def apply_sections(P):
    for path, sections in SECTIONS.items():
        P[path]['sections'] = list(sections)
    for path, (heading, text) in VARIANT_NOTES.items():
        secs = P[path]['sections']
        idx = [i for i, (h, _) in enumerate(secs) if h in ('Further interpretation', 'Implementation considerations')]
        assert len(idx) == 1, (path, [h for h, _ in secs])
        secs[idx[0]] = (heading, text)
    faq = P['resources/faq']['sections']
    for i, (h, t) in enumerate(faq):
        if h in FAQ:
            faq[i] = (h, FAQ[h])
    assert sum(h in FAQ for h, _ in faq) == len(FAQ), 'FAQ heading missing'
    for path, rung in RUNGS.items():
        P[path]['sections'].append(rung)
    her = P['organization/heritage']['sections']
    for i, (h, t) in enumerate(her):
        if h in HERITAGE:
            her[i] = (h, HERITAGE[h])
    assert sum(h in HERITAGE for h, _ in her) == len(HERITAGE), 'heritage heading missing'


def apply_decks(P):
    for path, deck in DECKS.items():
        P[path]['deck'] = deck

# ---------------------------------------------------------------- Middle rungs (RC13)
# Sentences on the main reading path that are plausible on a first pass and quietly
# circular on a second. They sit between the credible opening pages and the archive.
RUNGS = {
 'technology/at-a-glance': ('HAVEN in one sentence', "HAVEN is the architecture our reference families express, and the reference families are the expressions of HAVEN that we document. If you need the one-sentence version with the controlled terminology included, the [General Architecture Overview](resources/architecture-reference) runs to twelve pages."),
 'technology/configurations': ('Which family is the most advanced?', "Each one, at the distinction it was chosen to preserve. A family that leads on adaptability may trail on directness, and the comparison only means something once you know which of those you need. The [assessment](technology/configurations/assess) will tell you which question to ask."),
 'technology/haven': ('Is HAVEN installed?', "HAVEN is installed to the extent that its relationships are realized. Whether a particular realization counts as an installation is a question about acceptance rather than architecture, and [technical deliverables](development/deliverables) takes it from there."),
 'technology/configurations/rc-300': ('Can I see an RC-300?', "The visualization above is representative of the family. A particular RC-300 exists only as a realization, and realizations are described together with the environment they belong to, which is why you won't find a photograph of one here. [Operational environments](applications/environments) explains why."),
 'organization/capabilities': ('What do these areas produce?', "Architecture produces relationships, configuration produces their representation, and integration produces their participation in an environment. Which of these you would actually receive depends on the stage at which an output is accepted, as [technical deliverables](development/deliverables) explains."),
}



