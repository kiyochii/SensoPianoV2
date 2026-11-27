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
body=ParagraphStyle('body',fontName='Arial',fontSize=12,leading=17,alignment=TA_JUSTIFY,spaceAfter=8)
heading=ParagraphStyle('heading',parent=body,fontName='Arial-Bold',leading=17,leftIndent=18,spaceBefore=12,spaceAfter=10,keepWithNext=True)
li=ParagraphStyle('li',parent=body,leftIndent=36,bulletIndent=18,spaceAfter=5)
def p(t):return Paragraph(t,body)
def h(n,t):
 words=[w[0].upper()+'<font size="8.4">'+w[1:].upper()+'</font>' for w in t.split()]
 return Paragraph(str(n)+' '+' '.join(words),heading)
def bullet(t):return Paragraph(t,li,bulletText='•')
story=[h(16,'Semana 5'),p('Na Semana 5, o grupo realizou o aperfeiçoamento do som do SensoPiano. O piano permanece como o único instrumento disponível. O trabalho com os LEDs não pôde ser concluído, pois alguns componentes apresentaram problemas e foi necessário buscar outros para substituição.'),
h(17,'Atividades realizadas e resultados'),
bullet('<b>Aperfeiçoamento do som:</b> Foram implementadas as melhorias sonoras previstas para o piano.'),
bullet('<b>Instrumentos disponíveis:</b> O sistema continua utilizando apenas o timbre de piano. Não foram implementados novos instrumentos nesta semana.'),
bullet('<b>LEDs:</b> Alguns LEDs apresentaram problemas durante o trabalho. O grupo precisou buscar outros componentes, deixando a conclusão dessa etapa pendente.'),
h(18,'Análise em relação ao planejamento'),p('O planejamento previa aperfeiçoar o som, experimentar novos timbres e melhorar a sincronização dos LEDs. O aperfeiçoamento sonoro foi realizado, enquanto a ampliação para outros instrumentos não foi concluída: o piano continua sendo o único instrumento implementado.'),
p('Os problemas apresentados por alguns LEDs impediram concluir o trabalho de sincronização dos indicadores. A substituição dos componentes e a verificação do funcionamento conjunto de som e luzes permanecem como pendências.'),
h(19,'Próximas etapas'),p('Substituir os LEDs que apresentaram problemas, conferir suas conexões e testar cada indicador. Em seguida, retomar os ajustes de sincronização com as notas e com o avanço da sequência no modo Aprendizado, registrando o resultado dos testes.'),
p('Preservar as melhorias realizadas no som do piano e avaliar a inclusão de outros timbres em uma etapa posterior.'),
h(20,'Conclusões'),p('A Semana 5 resultou no aperfeiçoamento do som do piano. A implementação de novos instrumentos não foi concluída e o trabalho com os LEDs ficou pendente devido a problemas em alguns componentes, que motivaram a busca por substitutos.')]

src=fitz.open(root/'output/pdf/Semana4_T5B05_Relato.pdf')
def page(c,d):
 c.setFont('Arial',12);c.drawRightString(src[0].rect.width-57,src[0].rect.height-48,str(len(src)+d.page))
addition=root/'tmp/pdfs/relato_semana5_acrescimo.pdf'
SimpleDocTemplate(str(addition),pagesize=tuple(src[0].rect)[2:],leftMargin=62.7,rightMargin=62.7,topMargin=76,bottomMargin=48).build(story,onFirstPage=page,onLaterPages=page)
a=fitz.open(addition);assert len(a)==1,len(a)
src.insert_pdf(a)
out=root/'output/pdf/Semana5_T5B05_Relato.pdf';src.save(out)
check=fitz.open(out);original=fitz.open(root/'output/pdf/Semana4_T5B05_Relato.pdf')
for i in range(len(original)):
 assert original[i].get_pixmap().samples==check[i].get_pixmap().samples
check[-1].get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save(str(root/'tmp/pdfs/relato_semana5_final.png'))
print('PDF com 5 páginas; quatro páginas anteriores preservadas integralmente.')
