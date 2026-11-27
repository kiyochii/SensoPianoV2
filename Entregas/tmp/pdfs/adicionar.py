import pymupdf as fitz
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_JUSTIFY
src=fitz.open('Semana1_T5B05_Relato (1).pdf')
w,h=src[0].rect.width,src[0].rect.height
body=ParagraphStyle('body',fontName='Helvetica',fontSize=11,leading=15,alignment=TA_JUSTIFY,spaceAfter=12)
heading=ParagraphStyle('heading',fontName='Helvetica-Bold',fontSize=12,leading=16,textColor=HexColor('#092E87'),spaceAfter=16)
story=[Paragraph('SEMANA 2 – RELATO DAS ATIVIDADES',heading),Paragraph('Projeto SensoPiano – Bancada B5 – Turma 5',body),Spacer(1,10),Paragraph('Nesta semana, o grupo pretendia dar continuidade às atividades previstas no Planejamento da Semana 2. Entretanto, não foi possível seguir o planejamento, pois o protótipo do piano era muito pequeno e apresentava muitas interferências entre as teclas.',body),Paragraph('Diante dessa dificuldade, o grupo remodelou o piano para aumentar suas dimensões. Também foram realizadas a programação da interface web e a programação do firmware do microcontrolador.',body),Paragraph('Além disso, foram realizados testes para verificar o funcionamento da comunicação serial com o microcontrolador, utilizando o Analog Discovery.',body)]
def footer(c,d):
 c.setFont('Helvetica',9);c.drawRightString(w-57,h-30,str(len(src)+1))
SimpleDocTemplate('tmp/pdfs/acrescimo.pdf',pagesize=(w,h),leftMargin=57,rightMargin=57,topMargin=58,bottomMargin=62).build(story,onFirstPage=footer)
added=fitz.open('tmp/pdfs/acrescimo.pdf');src.insert_pdf(added)
out='output/pdf/Relato1_com_acrescimo_Semana2.pdf';src.save(out)
check=fitz.open(out);orig=fitz.open('Semana1_T5B05_Relato (1).pdf')
for i in range(len(orig)):
 assert orig[i].get_text()==check[i].get_text()
 assert orig[i].get_pixmap().samples==check[i].get_pixmap().samples
check[-1].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save('tmp/pdfs/acrescimo.png')
print('PDF verificado: 7 páginas originais intactas e 1 página acrescentada.')
