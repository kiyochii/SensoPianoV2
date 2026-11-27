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
story=[h(11,'Semana 4'),p('Na Semana 4, foram verificadas as conexões do SensoPiano e a comunicação com o ESP32. As conexões testadas funcionaram perfeitamente, incluindo a conexão com o ESP32, responsável por servir a aplicação web. Os LEDs ainda não foram implementados.'),
h(12,'Atividades e testes realizados'),
bullet('<b>Conexões do piano:</b> As conexões apresentaram funcionamento correto, sem falhas observadas nos testes realizados.'),
bullet('<b>Conexão com o ESP32:</b> A comunicação com o módulo funcionou corretamente. O ESP32 serve a aplicação web do projeto.'),
bullet('<b>LEDs:</b> A implementação dos indicadores luminosos permanece pendente; seu funcionamento ainda não foi testado.'),
h(13,'Análise em relação ao planejamento'),p('O Planejamento da Semana 4 previa testar o modo Aprendizado, incluindo a indicação das notas, o reconhecimento de respostas corretas e incorretas, o avanço da sequência, as métricas e a conclusão da atividade.'),
p('O resultado confirmado nesta semana foi o funcionamento das conexões, inclusive com o ESP32. Como os LEDs ainda não foram implementados, a indicação visual prevista para o modo Aprendizado permanece pendente. Não foram informados resultados dos demais testes do modo, portanto sua validação completa não é registrada como concluída neste relato.'),
h(14,'Próximas etapas'),p('Implementar os LEDs e conferir a correspondência entre as teclas e os indicadores. Em seguida, executar os testes do modo Aprendizado previstos no planejamento: início da sessão, respostas corretas e incorretas, avanço da sequência, contagem de tentativas, conclusão e reinício. Registrar os resultados e corrigir eventuais falhas.'),
h(15,'Conclusões'),p('Na Semana 4, foi confirmado o funcionamento das conexões do SensoPiano, incluindo a comunicação com o ESP32 que serve a aplicação web. A implementação dos LEDs e a validação completa do modo Aprendizado permanecem como próximos passos.')]

src=fitz.open(root/'output/pdf/Semana3_T5B05_Relato.pdf')
def page(c,d):
 c.setFont('Arial',12);c.drawRightString(src[0].rect.width-57,src[0].rect.height-48,str(len(src)+d.page))
addition=root/'tmp/pdfs/relato_semana4_acrescimo.pdf'
SimpleDocTemplate(str(addition),pagesize=tuple(src[0].rect)[2:],leftMargin=62.7,rightMargin=62.7,topMargin=76,bottomMargin=48).build(story,onFirstPage=page,onLaterPages=page)
a=fitz.open(addition);assert len(a)==1,len(a)
src.insert_pdf(a)
out=root/'output/pdf/Semana4_T5B05_Relato.pdf';src.save(out)
check=fitz.open(out);original=fitz.open(root/'output/pdf/Semana3_T5B05_Relato.pdf')
for i in range(len(original)):
 assert original[i].get_pixmap().samples==check[i].get_pixmap().samples
check[-1].get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save(str(root/'tmp/pdfs/relato_semana4_final.png'))
print('PDF com 4 páginas; três páginas anteriores preservadas integralmente.')
