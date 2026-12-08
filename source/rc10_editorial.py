"""First-contact editorial revision; retain established architecture and archives."""
def apply_rc10(P):
 def edit(path,deck,sections):
  P[path].update(deck=deck,sections=sections)
 edit('organization','Independent technology development. Established in Melbourne, Florida, in 1998.',[
 ('Our work','Our development programs cover systems architecture, technical development and applied integration. We work from the existing environment rather than assuming that it needs to be replaced. [What we do](organization/capabilities).'),
 ('From the early web to the present','The founders of Data Haven Labs were interested in a practical question: what could people do together once distance was no longer a barrier to sharing information? Work in five cities brought that question into eight disciplines. [Our story](organization/history).'),
 ('HAVEN','The current architecture is in its fourth generation. Its development draws on the work undertaken through the [Convergence Initiative](organization/convergence).')])
 edit('organization/capabilities','Three areas of development, supported by a common architecture.',[
 ('Systems architecture','Replacing a component often changes the assumptions made by the components around it. We identify those dependencies before deciding what can change. [Architecture and layers](technology/haven).'),
 ('Technical development','Our process separates requirements, reference selection and acceptance. A test result is only useful if the test addresses the requirement in question. [Development process](development).'),
 ('Applied integration','Where an existing arrangement can be retained, we consider it first. The [retained infrastructure example](applications/infrastructure) illustrates the difference between a successful replacement and a successful transition.'),
 ('Choosing a starting point','The four HAVEN reference families differ in their treatment of operating conditions and change. [Compare the families](technology/configurations/compare) or use the [configuration assessment](technology/configurations/assess).')])
 edit('organization/history','From Florida’s Space Coast to the Pacific Northwest.',[
 ('Established in 1998','Data Haven Labs began in Melbourne, Florida, with a group of young technologists who saw the emerging web as a way to work beyond geographical boundaries. Subsequent work in Boston, Little Rock, Jacksonville and Portland brought perspectives from aviation, healthcare, emergency services, transportation, digital communications, imaging, education and AI.'),
 ('A turning point','The [Convergence Initiative](organization/convergence) brought experience from those disciplines into a common development program. The first generation of HAVEN followed in 2012; the fourth was introduced in 2023. [Explore our heritage](organization/heritage).')])
 edit('organization/convergence','A turning point in the development of Data Haven Labs.',[
 ('The early work','For much of our early history, development followed individual applications. A question encountered in one discipline could remain isolated from similar work elsewhere. The Convergence Initiative changed how these questions were considered.'),
 ('A common reference','Two instruments can report the same number while measuring different things. Conversely, different readings can describe the same physical condition. A common reference helps distinguish these cases. This problem is discussed in the [Relational Integration Core](technology/haven/ric).'),
 ('The transition','The Initiative brought earlier development into a common program without requiring the earlier work to take a common form. Its completion was recorded separately from the resolution of the remaining questions. Several were revisited during the [Architectural Reconciliation of 2019](resources/archive/reconciliation).'),
 ('What it means today','A system may contain years of useful decisions that are not reflected in its specifications. Our starting point is the existing arrangement and the requirements it must meet, rather than a presumption of replacement. [See the infrastructure example](applications/infrastructure).'),
 ('From principle to application','The four current reference families address different operating conditions. Their common foundation allows the same development principles to be used without assuming the same solution. [Explore the reference families](technology/configurations).')])
 # Retain existing photo placement after renaming sections.
 P['organization/convergence']['photos']={'What it means today':'research'}
 edit('technology','HAVEN generation 04: architecture, reference families and technical documentation.',[
 ('Architecture','Five layers distinguish the underlying environment, relationships, continuity and application. [Explore the layers](technology/haven).'),
 ('Reference families','RC-100, RC-200, RC-300 and RC-400 address different conditions of use. [Compare configurations](technology/configurations/compare).'),
 ('Current documentation','The General Architecture Overview, revision 4.2, describes the current generation. [Read the reference](resources/architecture-reference).')])
 edit('technology/at-a-glance','A guide to the current architecture and its four reference families.',[
 ('A useful distinction','Moving a piece of equipment to a different room changes its location, not its identity. If its identifier includes the room number, however, every record that uses the identifier may need attention. HAVEN distinguishes the relationship from the representation used to record it.'),
 ('The architecture','The five layers address the underlying environment, relationships, continuity, adaptation and application. [See the layered model](technology/haven).'),
 ('Reference selection','The direct RC-100 reference suits limited change; RC-200 extends integration, RC-300 addresses adaptive conditions and RC-400 covers generalized contexts. [Compare the families](technology/configurations/compare) or follow the [equipment identification example](applications/in-practice).')])
 edit('applications','Illustrative engineering scenarios across different operating environments.',[
 ('Independent records','Two teams may use different identifiers for the same equipment. [Follow the equipment example](applications/in-practice).'),
 ('Existing infrastructure','A replacement can meet its own specification and still break a dependency elsewhere. [Review the retained infrastructure scenario](applications/infrastructure).'),
 ('Changing conditions','A requirement that was appropriate at one operating rate may be inappropriate at another. [Explore adaptive applications](applications/adaptive).'),
 ('Distributed work','Agreeing on a message format does not guarantee agreement on what the message means. [See distributed environments](applications/distributed).')])
 edit('development','Requirements, design, evaluation and acceptance.',[
 ('Before design','A requirement describes an intended result. Identify the conditions that must hold for that result to be useful. [Development methodology](development/methodology).'),
 ('Testing','A passing test cannot tell us whether we asked the right question. [Validation](development/validation).'),
 ('Handover','An approved drawing and an arrangement accepted for use are different outputs. [Development deliverables](development/deliverables).')])
