from pathlib import Path
import re
from content import P
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from reportlab.lib.enums import TA_LEFT
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
NAVY=colors.HexColor('#101c25'); STEEL=colors.HexColor('#526F80'); GREEN=colors.HexColor('#B6D47B')
# RC14: current publications use the house typefaces (static instances of Archivo cut from the web fonts, see
# source/fonts). Helvetica remains the fallback if the instances are missing.
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as _TTF
_F=Path(__file__).resolve().parent/'fonts'
try:
 for _n in ('Archivo-Regular','Archivo-Medium','Archivo-Title','Archivo-Display'): pdfmetrics.registerFont(_TTF(_n,str(_F/f'{_n}.ttf')))
 pdfmetrics.registerFontFamily('Archivo',normal='Archivo-Regular',bold='Archivo-Medium',italic='Archivo-Regular',boldItalic='Archivo-Medium')
 F_BODY,F_MED,F_TITLE,F_DISPLAY='Archivo-Regular','Archivo-Medium','Archivo-Title','Archivo-Display'
except Exception:
 F_BODY,F_MED,F_TITLE,F_DISPLAY='Helvetica','Helvetica','Helvetica-Bold','Helvetica-Bold'
DOCS=[('AR-001','HAVEN: General Architecture Overview','4.2','04 November 2026','resources/architecture-reference',['technology/haven','technology/haven/substrate','technology/haven/ric','technology/haven/scl','technology/haven/arl','technology/interoperability','technology/configurations','development/validation','technology/roadmap']),('RC-002','Generalized Reference Configuration','3.0','04 November 2026','resources/configuration-reference',['technology/configurations','technology/configurations/rc-100','technology/configurations/rc-200','technology/configurations/rc-300','technology/configurations/rc-400','applications/environments']),('MD-017','Continuity Assessment Methodology','2.1','17 August 2026','resources/continuity-methodology',['technology/haven/scl','development/validation','development/configuration']),('MD-025','Realization Maturity Classification','2.0','17 August 2026','development/maturity',['development/maturity','development/methodology','development/integration']),('IM-019','Reconciliation of Preliminary and Subsequent Frameworks','2.0','18 November 2020','resources/archive/im-019',['resources/archive/im-019']),('IM-027','Retrospective Classification of Unclassified Material','1.1','7 April 2022','resources/archive/im-027',['resources/archive/im-027'])]
S=getSampleStyleSheet()
S.add(ParagraphStyle(name='DocTitle',fontName=F_DISPLAY,fontSize=38,leading=40,textColor=NAVY,spaceAfter=18))
S.add(ParagraphStyle(name='Kicker',fontName=F_MED,fontSize=8.5,leading=13,textColor=STEEL,spaceAfter=12))
S.add(ParagraphStyle(name='SectionTitle',fontName=F_TITLE,fontSize=21,leading=25,textColor=NAVY,spaceAfter=14))
S['Normal'].fontName=F_BODY; S['BodyText'].fontName=F_BODY; S['BodyText'].fontSize=10.5; S['BodyText'].leading=16; S['BodyText'].spaceAfter=12
S['Heading2'].fontName=F_TITLE; S['Heading2'].fontSize=13; S['Heading2'].leading=17; S['Heading2'].textColor=STEEL; S['Heading2'].spaceBefore=12
S.add(ParagraphStyle(name='Term',fontName=F_MED,fontSize=10.5,leading=14,textColor=NAVY,spaceBefore=6,spaceAfter=2))
S.add(ParagraphStyle(name='Note',fontName=F_BODY,fontSize=9.5,leading=14,textColor=STEEL,spaceAfter=10))
S.add(ParagraphStyle(name='Item',parent=S['BodyText'],leftIndent=16,firstLineIndent=-12,spaceAfter=6))
S.add(ParagraphStyle(name='Toc',parent=S['BodyText'],spaceAfter=2,leading=15))
S.add(ParagraphStyle(name='Answer',parent=S['BodyText'],spaceAfter=6))

def para(t,style='BodyText'):
 # Convert authored web cross-references into linked PDF text; never expose source markup.
 pattern=r"\[([^\]]+)\]\(([a-z0-9/-]+)\)"
 parts=[]; last=0
 for m in re.finditer(pattern,t):
  parts.append(escape(t[last:m.start()]))
  parts.append(f'<link href="https://www.dhlab.us/{m[2]}/" color="#24576b">{escape(m[1])}</link>')
  last=m.end()
 parts.append(escape(t[last:]))
 return Paragraph(''.join(parts),S[style])
def grid(rows,widths):
 t=Table([[para(str(v),'Kicker' if i==0 else 'BodyText') for v in r] for i,r in enumerate(rows)],colWidths=widths,hAlign='LEFT'); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e6ecee')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.35,colors.HexColor('#b6c4cb')),('LEFTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),6)])); return t

def blocks(items):
 """Render RC14 front/back-matter items: plain paragraphs, ('item', text), ('term', no, term, definition, note), ('qa', q, a)."""
 out=[]
 for it in items:
  if isinstance(it,str): out.append(para(it))
  elif it[0]=='item': out.append(para(it[1] if re.match(r'[A-Z]\.\d',it[1]) else '\u2014 '+it[1],'Item'))   # numbered annex items carry no dash
  elif it[0]=='term':
   _,no,term,defn,note=it
   out.append(KeepTogether([para(f'{no}   {term}','Term'),para(defn)]+([para(f'Note 1 to entry: {note}','Note')] if note else [])))
  elif it[0]=='qa': out.append(KeepTogether([para(it[1],'Term'),para(it[2],'Answer')]))
 return out

def figure():
 d=Drawing(460,220)
 for i,(code,name) in enumerate([('AE','Application environment'),('ARL','Adaptive Realization Layer'),('SCL','Systems Continuity Layer'),('RIC','Relational Integration Core'),('FS','Foundational substrate')]):
  y=180-i*40; d.add(Rect(15,y,430,28,fillColor=colors.HexColor('#e8eef0') if i!=2 else GREEN,strokeColor=STEEL,strokeWidth=.6)); d.add(String(26,y+10,code,fontName=F_TITLE,fontSize=10,fillColor=NAVY)); d.add(String(93,y+10,name,fontName=F_BODY,fontSize=10,fillColor=NAVY));
  if i<4: d.add(Line(230,y,230,y-12,strokeColor=STEEL))
 return d

EXPANSIONS={
 'technology/haven/substrate': ('Substrate substitution','Consider two representations of a directed relationship, one expressed by an adjacency matrix and the other by a list of ordered pairs. The representations differ in storage requirements and access patterns, yet preserve the same edge set. This distinction provides a useful model for substrate independence: preservation is established with respect to specified characteristics, not every property of the representation. The example does not establish that the relevant characteristics of a particular HAVEN realization are limited to its relational topology.'),
 'technology/haven/ric': ('Relational mapping','A relationship may be directional, reciprocal, or conditional upon a third element. Merely identifying the participating elements therefore does not fully characterize the relationship. For example, the directed relations A to B and B to A are distinguishable even when the set of participating elements is unchanged. The integration model preserves this distinction where directionality is significant to subsequent characterization.'),
 'technology/haven/scl': ('Illustrative continuity criterion','Let a representation contain a set of relationships R, and let a subsequent representation contain R prime. A mapping between the two may preserve selected relationships without preserving every property of either representation. Continuity assessment first identifies the subset of relationships relevant to the intended comparison. The selection of that subset is an independent consideration; agreement between the representations cannot establish its relevance.'),
 'technology/haven/arl': ('Context and realization','A configuration may be valid with respect to its internal specification while remaining unsuitable for a context in which the specification is applied. This is familiar in engineering: a correctly implemented measurement interface may provide a quantity that is irrelevant to the decision being made. The realization model distinguishes internal correspondence from contextual utility without prescribing a single interpretation of utility.'),
 'technology/interoperability': ('Boundary conditions','A common representation can facilitate exchange without ensuring that the recipient interprets the exchanged characteristics in an equivalent manner. Structural compatibility is thus necessary in some contexts but insufficient to establish functional interoperability. The interface designation identifies where the relationship is characterized; it does not itself establish how the relationship is realized.'),
 'technology/roadmap': ('Generation designation','A generation change is not assigned solely on the basis of the number of revised elements. A change affecting the relationship between integration and continuity may be architecturally consequential even when its implementation is limited. The converse is also possible: extensive modification of configuration-dependent characteristics may preserve the generalized architecture. The current generation designation remains appropriate where the latter distinction is maintained.'),
 'technology/configurations/rc-100': ('Reference boundary','The foundational family provides a useful comparative baseline because its reference relationships are established prior to contextual extension. The baseline should not be interpreted as an assertion that all relevant contextual conditions are fixed. Where the conditions of direct realization have not been established, the reference remains available for characterization but does not determine configuration suitability.'),
 'technology/configurations/rc-200': ('Boundary extension','The extension of a relational boundary increases the set of relationships available for characterization. This is distinct from an increase in functional capacity. The significance of an additional relationship depends upon its participation in the realization environment. Accordingly, extended integration is characterized relative to the original boundary rather than through a generalized capacity measure.'),
 'technology/configurations/rc-300': ('Adaptive reference','The distinction between contextual and structural variability is maintained throughout the adaptive family. A change in context may alter the relevance of an otherwise unchanged relationship; a structural change may leave its relevance unchanged. The reference configuration accommodates either circumstance, subject to independent characterization of the associated continuity requirement.'),
 'technology/configurations/rc-400': ('Composite representation','A composite reference may contain relationships whose significance is local to an individual context and relationships whose significance extends across contexts. The latter should not be inferred solely from the former. The identification of cross-context significance is a matter of comparative characterization rather than a consequence of the number of contexts represented.'),
}

def generate():
 dest=ROOT/'public'; dest.mkdir(exist_ok=True)
 for code,title,rev,date,path,parts in DOCS:
  ident='DHLAB-'+code; story=[Spacer(1,55),para('DATA HAVEN LABS  /  TECHNICAL REFERENCE SERIES','Kicker'),para(title,'DocTitle'),para(f'{ident}   |   REVISION {rev}   |   {date}','Kicker'),Spacer(1,18)]
  if code.startswith(('AR','RC')): story += [figure(),para('FIG. 01 — Generalized architectural relationships. Implementation-specific elements omitted.','Kicker')]
  if code.startswith(('AR','RC')): story.append(PageBreak())
  if code=='AR-001':
   import rc14_documents as R
   story += [para('Foreword','SectionTitle')]+blocks(R.FOREWORD)+[para('Contents','Heading2'),para('Foreword','Toc')]
   story += [para(f'{n}   {t}','Toc') for n,t,_ in R.GENERAL]
   story += [para(f'{i:02d}   {P[p]["title"]}','Toc') for i,p in enumerate(parts,1)]
   story += [para(f'Annex {a} ({k})   {t}','Toc') for a,k,t,_ in R.ANNEXES]+[para('Revision record','Toc'),PageBreak()]
   story += [para(f'{ident} / GENERAL','Kicker'),para('0   General','SectionTitle')]
   for n,t,items in R.GENERAL: story += [para(f'{n}   {t}','Heading2')]+blocks(items)
   story.append(PageBreak())
  else:
   story += [Spacer(1,12),para('Scope and applicability','Heading2'),para('This reference establishes the interpretive basis for the considerations identified within its scope. Configuration-specific determinations remain associated with the relevant realization environment.'),para('Contents','Heading2')]
   for i,p in enumerate(parts,1): story.append(para(f'{i:02d}   {P[p]["title"]}'))
   story.append(PageBreak())
  for i,p in enumerate(parts,1):
   entry=P[p]; story += [KeepTogether([para(f'{ident} / SECTION {i:02d}','Kicker'),para(entry['title'],'SectionTitle'),para(entry['deck'])])]
   for h,t in entry['sections']: story += [para(h,'Heading2'),para(t)]
   if p in EXPANSIONS:
    h,t=EXPANSIONS[p]; story += [para(h,'Heading2'),para(t)]
   if p=='technology/haven': story += [KeepTogether([figure(),para('FIG. 02 — Layer designation is independent of substrate implementation.','Kicker')])]
   if p=='development/validation': story += [para('Generalized evaluation expression','Heading2'),para('E(q,c) = sum of w_i(c) times phi_i(q,c), for i = 1, 2, 3. The nonnegative weights sum to unity. The constituent measures require a common normalized representation before aggregation.'),para('The expression specifies the form of evaluation rather than an evaluative result.')]
   if p=='development/maturity': story += [KeepTogether([grid([['Level','Designation']]+[[i,n] for i,n in enumerate(['Antecedent','Formulated','Defined','Integrated','Configured','Evaluated','Realized','Sustained'])],[100,360])])]
   if p=='technology/configurations': story += [grid([['Family','Environment','Continuity'],['RC-100','OE-A','C0–C1'],['RC-200','OE-B','C1–C2'],['RC-300','OE-C / OE-D','C1–C3'],['RC-400','OE-X','Context-dependent']],[110,150,200])]
   if i<len(parts): story.append(Spacer(1,20))
  if code=='AR-001':
   for a,k,t,items in R.ANNEXES: story += [PageBreak(),para(f'{ident} / ANNEX {a}','Kicker'),para(f'Annex {a}','SectionTitle'),para(f'({k})','Kicker'),para(t,'Heading2')]+blocks(items)
  story += [Spacer(1,24),para('Interpretation and associated references','SectionTitle'),para('The significance of the relationships presented in this document is dependent upon the level at which the associated characteristics are represented. Generalized descriptions should be interpreted in conjunction with the relevant configuration documentation.' if code=='AR-001' else 'The generalized architectural basis for interpreting the considerations presented here is established in the General Architecture Overview. Configuration-specific interpretation does not supersede the architectural relationships on which it depends.'),para('Associated references','Heading2')]
  for other,ot,orev,od,op,_ in DOCS:
   if other!=code: story.append(Paragraph(f'<link href="https://www.dhlab.us/{op}/" color="#526F80">DHLAB-{other} — {escape(ot)}</link>',S['BodyText']))
  if code=='AR-001': story += [KeepTogether([para('Revision record','Heading2'),grid(R.REVISIONS,[75,105,280]),para(R.REVISION_NOTE,'Note'),para('End of document','Kicker')])]
  else: story += [para('Revision record','Heading2'),grid([['Revision','Date','Disposition'],[rev,date,'Current reference']],[75,145,240]),para('End of document','Kicker')]
  def frame(c,d):
   c.setFillColor(NAVY); c.rect(0,762,612,30,fill=1,stroke=0); c.setFillColor(colors.white); c.setFont(F_MED,8); c.drawString(72,773,'DATA HAVEN LABS'); c.drawRightString(540,773,ident+' / REV '+rev); c.setStrokeColor(STEEL); c.line(72,49,540,49); c.setFillColor(STEEL); c.setFont(F_BODY,8); c.drawString(72,34,'Technical reference  /  www.dhlab.us'+('' if code.startswith('IM') else '  /  Uncontrolled when printed')); c.drawRightString(540,34,str(d.page))
  SimpleDocTemplate(str(dest/(ident+'.pdf')),pagesize=(612,792),leftMargin=72,rightMargin=72,topMargin=52,bottomMargin=64,title=title,author='Data Haven Labs').build(story,onFirstPage=frame,onLaterPages=frame)
if __name__=='__main__': generate()
