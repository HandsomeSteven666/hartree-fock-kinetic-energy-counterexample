"""Build the complete mathematical PDF and its check-results appendix."""
from pathlib import Path
import json
import subprocess
import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from pypdf import PdfReader, PdfWriter

ROOT=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(ROOT/'verify_algebra.py')],cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
for _ in range(3):
    p=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','paper.tex'],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if p.returncode:
        print(p.stdout[-12000:])
        raise SystemExit(p.returncode)

result=json.loads((ROOT/'verification_results.json').read_text())
styles=getSampleStyleSheet()
styles.add(ParagraphStyle('NoteBody',fontName='Times-Roman',fontSize=9.8,leading=13.6,spaceAfter=8))
styles.add(ParagraphStyle('NoteTitle',fontName='Helvetica-Bold',fontSize=17,leading=22,spaceAfter=14,textColor=colors.HexColor('#17354b')))
styles.add(ParagraphStyle('NoteSmall',fontName='Times-Roman',fontSize=8.5,leading=11.5,spaceAfter=5))
story=[Paragraph('Supplement: exact algebra checks',styles['NoteTitle']),
       Paragraph('Version 3 | 30 November 2026',styles['NoteBody']),
       Paragraph('The following checks were executed successfully when this document was built. They concern exact identities and rational constant comparisons. They do not replace the analytical arguments, prove the full theorem in a proof assistant, or certify a numerical counterexample tuple.',styles['NoteBody'])]
for i,item in enumerate(result['checks'],1):
    story.append(Paragraph(f"<b>{i}. {item['name']} - PASS.</b> {item['detail']}",styles['NoteSmall']))
story.append(Spacer(1,12))
story.append(Paragraph(f"<b>Result:</b> {result['check_count']} checks passed. The full mathematical argument and its assumptions appear in the preceding manuscript.",styles['NoteBody']))
appendix=ROOT/'check_results.pdf'
SimpleDocTemplate(str(appendix),pagesize=A4,leftMargin=52,rightMargin=52,topMargin=50,bottomMargin=45).build(story)
writer=PdfWriter()
for path in [ROOT/'paper.pdf',appendix]:
    writer.append(PdfReader(str(path)))
writer.add_metadata({'/Title':'Hartree-Fock kinetic energy: analytical construction and adversarial audit','/Author':'Research proof manuscript','/Subject':'Version 3, 30 November 2026; general local external potentials'})
output=ROOT/'Hartree_Fock_kinetic_counterexample_proof.pdf'
with output.open('wb') as stream: writer.write(stream)
print(f'PDF: {output}')
print(f'Pages: {len(writer.pages)}')
print(f'Checks: {result["check_count"]}')
