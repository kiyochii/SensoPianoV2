from pathlib import Path
import pymupdf as fitz
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
root=Path('/Users/danshoji/SensoPianoV2/Entregas')
for name,file in [('Arial','Arial.ttf'),('Arial-Bold','Arial Bold.ttf')]:
 pdfmetrics.registerFont(TTFont(name,'/System/Library/Fonts/Supplemental/'+file))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold')
body=ParagraphStyle('body',fontName='Arial',fontSize=12,leading=19,alignment=TA_JUSTIFY,spaceAfter=10)
heading=ParagraphStyle('heading',parent=body,fontName='Arial-Bold',leading=17,leftIndent=18,spaceBefore=12,spaceAfter=10,keepWithNext=True)
li=ParagraphStyle('li',parent=body,leftIndent=36,bulletIndent=18,spaceAfter=5)
def p(t):return Paragraph(t,body)
def h(n,t):
 words=[w[0].upper()+'<font size="8.4">'+w[1:].upper()+'</font>' for w in t.split()]
 return Paragraph(str(n)+' '+' '.join(words),heading)
def bullet(t):return Paragraph(t,li,bulletText='•')
story=[h(7,'Semana 3'),p('Na Semana 3, as atividades do SensoPiano se concentraram na preparação da nova estrutura e na verificação das novas conexões. Foram realizadas a reimpressão 3D do piano, a desmontagem do protótipo antigo e os testes das novas conexões.'),
bullet('<b>Reimpressão 3D:</b> Foi realizada uma nova impressão 3D do piano, dando continuidade à remodelagem registrada na Semana 2.'),
bullet('<b>Desmontagem do protótipo antigo:</b> O piano anterior foi desmontado para dar continuidade à substituição da estrutura.'),
bullet('<b>Novas conexões:</b> Foram realizados testes nas novas conexões do piano.'),
h(8,'Testes realizados'),p('Os testes desta semana se limitaram às novas conexões. Não foram registrados neste relato resultados individuais por conexão, LED ou switch, nem medições quantitativas. A aprovação de todos os componentes deverá ser documentada durante a continuidade dos testes.'),
h(9,'Análise técnica e pendências'),p('Em relação ao planejamento da Semana 3, foram realizadas as etapas de reimpressão, desmontagem do protótipo antigo e teste das novas conexões. A remontagem completa do piano e a verificação integrada de teclas, LEDs e switches permanecem pendentes.'),
p('Na próxima etapa, será necessário remontar o piano na estrutura reimpressa, conferir o movimento das teclas e testar individualmente os LEDs e switches. Em seguida, deverá ser verificada a correspondência entre cada tecla, sua entrada e o indicador visual, registrando os resultados e eventuais correções.'),
h(10,'Conclusões'),p('A Semana 3 avançou na substituição da estrutura física do SensoPiano, com a nova impressão 3D, a desmontagem do piano antigo e os testes das novas conexões. A continuidade do trabalho será dedicada à remontagem e à verificação do funcionamento do conjunto.')]

src=fitz.open(root/'output/pdf/Semana2_T5B05_Relato.pdf')
def page(c,d):
 c.setFont('Arial',12);c.drawRightString(src[0].rect.width-57,src[0].rect.height-48,str(len(src)+d.page))
addition=root/'tmp/pdfs/relato_semana3_acrescimo.pdf'
SimpleDocTemplate(str(addition),pagesize=tuple(src[0].rect)[2:],leftMargin=62.7,rightMargin=62.7,topMargin=76,bottomMargin=48).build(story,onFirstPage=page,onLaterPages=page)
a=fitz.open(addition);assert len(a)==1,len(a)
src.insert_pdf(a)
out=root/'output/pdf/Semana3_T5B05_Relato.pdf';src.save(out)
check=fitz.open(out);original=fitz.open(root/'output/pdf/Semana2_T5B05_Relato.pdf')
for i in range(len(original)):
 assert original[i].get_pixmap().samples==check[i].get_pixmap().samples
check[-1].get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save(str(root/'tmp/pdfs/relato_semana3_final.png'))
print('PDF com 3 páginas; duas páginas anteriores preservadas integralmente.')
