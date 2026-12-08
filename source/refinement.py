"""Build 0.8: editorial articles and contextual reading routes."""
def refine_routes(P):
 def add(slug,title,deck,sections,links):
  P['perspectives/'+slug]=dict(title=title,deck=deck,sections=sections,links=links,kind='journal')
 add('redundancy','When redundancy introduces new failure modes','TP-012 · Reliability and common dependencies',[
 ('The independence assumption','Two parallel components, each with a probability of failure of 0.01 during a specified mission, have a joint failure probability of 0.0001 if failures are independent and either component alone can perform the required function. This improvement depends critically on the independence assumption.'),
 ('A common dependency','Suppose both components depend on a shared controller with mission failure probability 0.005. Conditional on the controller surviving, assume the two components fail independently with probability 0.01 each. The probability of system failure is then 0.005 + 0.995 × 0.0001 = 0.0050995, or approximately 0.51%. The shared dependency dominates the result.'),
 ('Failure introduced by redundancy','A second component may require arbitration, synchronization or switching. If these functions introduce a new single point of failure, the redundant design can be less reliable than the original. For example, a mandatory controller with a 2% failure probability would outweigh the improvement from the two parallel components in the preceding model.'),
 ('Scope of the model','These are illustrative mission probabilities, not measured failure rates. Repair, diagnostic coverage, environmental correlation and degraded operation require more elaborate models. Independence is a modeling assumption, not a consequence of drawing two separate boxes.'),
 ('Design implication','Establish the failure boundary before counting redundant elements. Physical separation is useful only to the extent that it reduces relevant shared dependencies. A dependency model is often a better starting point than a component inventory.')],['resources/standards/210','perspectives/local-optimization','technology/haven/ric'])
 add('compatibility','Compatibility is not interoperability','TP-016 · Interfaces and functional meaning',[
 ('Three different tests','Two devices may share a connector and electrical signaling convention without sharing a message format. Two applications may exchange syntactically valid messages without agreeing on their meaning. Compatibility at one layer is therefore insufficient evidence of interoperability at another.'),
 ('An example in telemetry','Consider two services exchanging a numeric temperature value of 20. Both can parse the number, but one interprets it as degrees Fahrenheit and the other as degrees Celsius. Their representations are syntactically compatible while their semantics differ. The corresponding physical temperatures are approximately −6.67 °C and 20 °C, a difference of 26.67 °C.'),
 ('Time and state','Even agreement on units may be insufficient. A receiver that interprets an old observation as a current measurement can make a wrong decision despite receiving a correctly encoded value. Timestamp semantics, permitted age, missing-value handling and ordering assumptions form part of the interface contract.'),
 ('Testing the relationship','An interface test should exercise valid inputs, boundary values, malformed inputs, stale observations and recovery after interruption. A useful acceptance criterion specifies the behavior expected at the receiving system, not merely successful transmission.'),
 ('Design implication','Interoperability is a property of a relationship under stated conditions. Its evaluation must establish which relationships are relevant and what constitutes their preservation.')],['technology/interoperability','resources/standards/310','applications/environments'])
 add('technical-completion','The problem of defining technical completion','TP-019 · Engineering methodology and acceptance',[
 ('Completion is a decision','An engineering activity is complete when its agreed acceptance criteria have been satisfied. That decision is distinct from establishing that every conceivable use of its output is safe, effective or desirable. A finite project requires a finite scope.'),
 ('A verification example','A sensor specified to measure between 0 and 100 units with error no greater than 1 unit can be verified against a calibrated reference. Passing ten test points does not logically establish performance at every intervening point. Additional assumptions about linearity, hysteresis and uncertainty determine how far the observations can be generalized.'),
 ('Uncertainty at the limit','A measured error of 0.9 units with expanded measurement uncertainty of 0.3 units is not equivalent to proof that the true error is below 1 unit. A conservative acceptance rule could require the magnitude of measured error plus expanded uncertainty to be no greater than the tolerance. Under that rule the result does not pass, since 1.2 exceeds 1.0. Other decision rules allocate risk differently.'),
 ('Closure and change','Acceptance criteria can be met even though future requirements remain unknown. A later change in requirements may reopen a previously completed activity without invalidating the original decision. Maintaining the version of the acceptance basis is therefore essential.'),
 ('Design implication','Specify what completion means before testing for it. Where the acceptance basis changes, distinguish a change in the system from a change in the judgment applied to it.')],['development/validation','development/maturity','development/configuration'])
 for slug in ['redundancy','compatibility','technical-completion']: P['perspectives']['links'].append('perspectives/'+slug)
 # Contextual onward references, placed after the section that motivates them.
 routes={
 'technology/haven':[('technology/configurations/rc-300','For a configuration-level interpretation, examine the adaptive realization family.'),('resources/architecture-reference','The General Architecture Overview establishes the complete generalized model.')],
 'technology/configurations/rc-300':[('technology/configurations/variant-320','For the combined-variability case, see the RC-320 specification.')],
 'technology/configurations/variant-320':[('resources/standards/310','The equivalence criteria determine which relationships remain significant after transition.'),('applications/environments','Operational classifications establish the context for selecting a reference.')],
 'resources/standards/310':[('resources/archive/reconciliation','The distinction between intrinsic and contextual continuity originates in the 2019 reconciliation.')],
 'resources/archive/reconciliation':[('resources/archive/terminology-history','Earlier definitions should be interpreted using the retained terminology supplement.')],
 'resources/archive/terminology-history':[('resources/architecture-reference','For the contemporary interpretation, consult the current architecture reference.')],
 'resources/architecture-reference':[('resources/configuration-reference','Implementation-dependent considerations are treated in the generalized configuration reference.')],
 'resources/configuration-reference':[('resources/architecture-reference','The architectural basis of the configuration model is established in the General Architecture Overview.')],
 'resources/archive/designations':[('resources/archive/rc-000','The retained null designation is treated separately from unassigned designations.')],
 'organization/history':[('resources/archive/reconciliation','See the historical record of the 2019 architectural transition.')],
 'development/validation':[('perspectives/technical-completion','For the distinction between evaluation and acceptance, see Technical Perspective TP-019.')],
 'technology/interoperability':[('perspectives/compatibility','The distinction between interface compatibility and functional interoperability is illustrated in TP-016.')],
 'technology/haven/ric':[('perspectives/redundancy','Shared dependencies are examined in Technical Perspective TP-012.')],
 }
 for path,refs in routes.items():
  d=P[path]; d['reading_refs']=refs; d['links']+= [p for p,_ in refs]
 # Keep archival surprises discoverable via their relevant records, rather than top-level menus.
 P['technology/configurations/variant-340']['reading_refs']=[('resources/archive/designations','For the intervening RC-330 designation, consult the retained designation register.')]
 P['technology/configurations/variant-340']['links'].append('resources/archive/designations')
