import pymupdf as fitz
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
src=fitz.open('Semana1_T5B05_Relato (1).pdf')
src[0].get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(95,52,495,150)).save('tmp/pdfs/logos.png')
blue=HexColor('#092E87')
styles={
'b':ParagraphStyle('b',fontName='Helvetica',fontSize=10.5,leading=14,alignment=TA_JUSTIFY,spaceAfter=10),
'h':ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=12,leading=16,textColor=blue,spaceBefore=14,spaceAfter=10),
't':ParagraphStyle('t',fontName='Helvetica-Bold',fontSize=14,leading=19,textColor=blue,alignment=TA_CENTER,spaceAfter=7),
'c':ParagraphStyle('c',fontName='Helvetica',fontSize=10,leading=14,alignment=TA_CENTER,spaceAfter=6),
'cell':ParagraphStyle('cell',fontName='Helvetica',fontSize=10,leading=13),
}
def p(s,style='b'): return Paragraph(s,styles[style])
def table(rows,widths):
 t=Table([[p(str(c),'cell') for c in row] for row in rows],colWidths=widths,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor('#D0D0D0')),('GRID',(0,0),(-1,-1),.4,HexColor('#777777')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
 return t
story=[Image('tmp/pdfs/logos.png',width=360,height=88.2),p('ESCOLA POLITÉCNICA DA UNIVERSIDADE DE SÃO PAULO','c'),p('Departamento de Engenharia de Computação e Sistemas Digitais','c'),p('<b>PCS3645 – Laboratório de Projeto de Sistemas Digitais II</b>','c'),Spacer(1,8),p('SEMANA 2 – RELATO DAS ATIVIDADES','t'),p('Projeto SensoPiano – Piano interativo para aprendizagem musical','c'),p('Bancada B5 – Turma 5 – Prof. Paulo Cugnasca','c'),Spacer(1,8),table([['<b>Integrante</b>','<b>Número USP</b>'],['Dan Kiyochi Shoji','15446687'],['Henrique Mantovan Carvalho','15459177'],['Kauê Barbosa Moreira da Rocha','14586112'],['Yuhang Fang','18442107']],[345,136]),p('1 Introdução','h'),p('Este relato registra as atividades realizadas pela Bancada B5 no desenvolvimento do SensoPiano durante a Semana 2 e preserva o registro do trabalho realizado na Semana 1. O SensoPiano é um piano interativo de 12 teclas, com luzes e sons, voltado à aprendizagem musical de crianças com Transtorno do Espectro Autista (TEA), com acompanhamento de um mediador.'),p('2 Atividades realizadas na Semana 1','h'),table([['<b>Atividade</b>','<b>Registro do que foi realizado</b>'],['Adaptação inicial do código','O grupo retomou e modificou o código da disciplina passada, iniciando sua adaptação ao SensoPiano.'],['Montagem de bancada','A montagem foi realizada com base no SensoPiano – Esquemático de bancada, Revisão A.'],['Dashboard no Figma','Foi desenhada uma primeira interface para o mediador, com métricas e informações da atividade.'],['Mock do dashboard','Foi preparado um mock para demonstrar visualmente a proposta da interface.'],['Comunicação entre módulos','Foi implementada a comunicação em um único sentido. Ao final da Semana 1, o fluxo de retorno permanecia pendente.']],[145,336]),PageBreak(),p('3 Atividades realizadas na Semana 2','h'),p('O grupo pretendia dar continuidade às atividades previstas no Planejamento da Semana 2. Entretanto, não foi possível seguir o planejamento, pois o protótipo do piano era muito pequeno e apresentava muitas interferências entre as teclas. Por isso, o trabalho da semana concentrou-se na remodelagem do piano, na programação e nos testes de comunicação serial.'),table([['<b>Atividade</b>','<b>Registro do que foi realizado</b>','<b>Situação</b>'],['Remodelagem do piano','O piano foi remodelado para aumentar suas dimensões, em resposta ao tamanho reduzido do protótipo e às interferências entre as teclas.','Realizada'],['Programação da interface web','Foi realizada a programação da interface web do projeto.','Realizada'],['Programação do firmware','Foi realizada a programação do firmware do microcontrolador.','Realizada'],['Teste da comunicação serial','Foram realizados testes com o Analog Discovery para verificar o funcionamento da comunicação serial com o microcontrolador.','Realizado']],[123,285,73]),p('4 Registro técnico da semana','h'),p('A remodelagem alterou as dimensões do piano em relação ao protótipo anterior. Na parte de software, o grupo trabalhou na programação da interface web e do firmware do microcontrolador. A comunicação serial com o microcontrolador foi testada utilizando o Analog Discovery.'),p('5 Conclusão','h'),p('Na Semana 1, o grupo iniciou a adaptação do código, realizou a montagem de bancada, desenhou o dashboard no Figma, preparou o mock da interface e implementou a comunicação em um sentido. Na Semana 2, remodelou o piano para torná-lo maior, programou a interface web e o firmware do microcontrolador e realizou testes de comunicação serial com o Analog Discovery.')]
def page(c,d):
 c.setFont('Helvetica',9);c.drawRightString(A4[0]-57,A4[1]-30,str(d.page))
out='output/pdf/Semana2_T5B05_Relato.pdf'
SimpleDocTemplate(out,pagesize=A4,leftMargin=57,rightMargin=57,topMargin=40,bottomMargin=45).build(story,onFirstPage=page,onLaterPages=page)
doc=fitz.open(out)
for i,pg in enumerate(doc): pg.get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(f'tmp/pdfs/revisado-{i+1}.png')
text=''.join(pg.get_text() for pg in doc)
assert not any(s in text.lower() for s in ['pitch','miro'])
print('Páginas:',len(doc))
