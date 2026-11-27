import pymupdf as fitz
from reportlab.platypus import *
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER,TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Arial','/System/Library/Fonts/Supplemental/Arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold','/System/Library/Fonts/Supplemental/Arial Bold.ttf'))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial',boldItalic='Arial-Bold')
src=fitz.open('AnoPassado.pdf');src[0].get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(105,99,501,190)).save('tmp/pdfs/modelo-logos.png')
styles={
'b':ParagraphStyle('b',fontName='Arial',fontSize=12,leading=19,alignment=TA_JUSTIFY,spaceAfter=10),
'li':ParagraphStyle('li',fontName='Arial',fontSize=12,leading=19,alignment=TA_JUSTIFY,leftIndent=36,firstLineIndent=0,bulletIndent=18,spaceAfter=3),
'h':ParagraphStyle('h',fontName='Arial-Bold',fontSize=12,leading=17,leftIndent=18,spaceBefore=12,spaceAfter=10,keepWithNext=True),
'c':ParagraphStyle('c',fontName='Arial',fontSize=12,leading=15,alignment=TA_CENTER),
'blue':ParagraphStyle('blue',fontName='Arial',fontSize=15,leading=19,alignment=TA_CENTER,textColor=HexColor('#000080')),
'cell':ParagraphStyle('cell',fontName='Arial-Bold',fontSize=11,leading=15),
}
def p(t,s='b'):return Paragraph(t,styles[s])
def li(t):return Paragraph(t,styles['li'],bulletText='•')
def h(n,t):
 words=[]
 for word in t.split():words.append(word[0].upper()+'<font size="8.4">'+word[1:].upper()+'</font>')
 return p(str(n)+'   '+' '.join(words),'h')
logo=Table([[Image('tmp/pdfs/modelo-logos.png',width=370,height=85)]],colWidths=[500]);logo.setStyle(TableStyle([('ALIGN',(0,0),(-1,-1),'CENTER')]))
header=[logo,Spacer(1,14),p('ESCOLA POLITÉCNICA DA UNIVERSIDADE DE SÃO PAULO','c'),p('Departamento de Engenharia de Computação e Sistemas Digitais','c'),Spacer(1,13),p('<b><font size="13.8">PCS3645 – LABORATÓRIO DE PROJETO DE SISTEMAS DIGITAIS II</font></b>','blue')]
ident=[p('Semanas 1 e 2 – Projeto SENSOPIANO','blue'),p('<font size="14">Relato da Bancada B5 – Turma 05 – Prof. Paulo Cugnasca</font>','blue'),Spacer(1,13),p('<font size="14">Data de Emissão: 04 de Novembro de 2026.</font>','blue')]
rows=[[header,''],[ident,'']]
for name,usp in [('Dan Kiyochi Shoji','15446687'),('Henrique Mantovan Carvalho','15459177'),('Kauê Barbosa Moreira da Rocha','14586112'),('Yuhang Fang','18442107')]:rows.append([p('Nome: '+name,'cell'),p('Número USP: '+usp,'cell')])
t=Table(rows,colWidths=[326,198],hAlign='CENTER');t.setStyle(TableStyle([('SPAN',(0,0),(1,0)),('SPAN',(0,1),(1,1)),('GRID',(0,0),(-1,-1),.7,HexColor('#000000')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,1),6),('BOTTOMPADDING',(0,0),(-1,1),6),('TOPPADDING',(0,2),(-1,-1),7),('BOTTOMPADDING',(0,2),(-1,-1),7)]))
teststyle=ParagraphStyle('test',fontName='Arial',fontSize=10,leading=14)
def tp(x):return Paragraph(x,teststyle)
tests=Table([[tp(c) for c in row] for row in [
['<b>Teste</b>','<b>Verificação</b>','<b>Comportamento esperado</b>','<b>Resultado</b>'],
['Configuração UART','Comunicação serial com o microcontrolador, utilizando o Analog Discovery.','Recepção a 115200 baud, 8 bits, sem paridade e 1 bit de parada (8N1).','OK'],
['Recepção de notas','Recepção de bytes de notas na UART1, RX no GPIO 16.','Decodificação da nota nos bits 0 a 3 e da oitava nos bits 4 a 6.','OK'],
['Recepção de métricas','Recepção de mensagens de métricas na UART2, RX no GPIO 17.','Leitura dos campos de acertos, erros, tentativas e conclusão, em mensagens iniciadas por M e terminadas em CR/LF.','OK']
]],colWidths=[83,135,194,70],hAlign='CENTER')
tests.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor('#EEEEEE')),('GRID',(0,0),(-1,-1),.6,HexColor('#000000')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
story=[t,h(1,'Introdução'),p('Este relato registra as atividades das duas primeiras semanas do SensoPiano. Na Semana 2, as interferências entre as teclas do protótipo motivaram sua remodelagem, acompanhada da programação da interface web e do firmware e de testes de comunicação serial.'),h(2,'Semana 1'),li('<b>Código e montagem:</b> O código da disciplina passada foi adaptado e a montagem de bancada foi realizada com base no esquemático do SensoPiano, Revisão A.'),li('<b>Dashboard e mock:</b> Foram desenhados o dashboard no Figma e o mock da interface para o mediador.'),li('<b>Comunicação:</b> Foi implementada em um sentido; ao final da Semana 1, o fluxo de retorno permanecia pendente.'),PageBreak(),h(3,'Semana 2'),p('O grupo realizou as seguintes atividades:'),li('<b>Remodelagem do piano:</b> O piano foi remodelado para aumentar suas dimensões, em resposta ao tamanho reduzido do protótipo e às interferências entre as teclas.'),li('<b>Interface web:</b> Foi realizada a programação da interface web do projeto, dando continuidade ao trabalho inicial de dashboard e mock.'),li('<b>Firmware do microcontrolador:</b> Foi realizada a programação do firmware do microcontrolador.'),li('<b>Comunicação serial:</b> Foram realizados testes com o Analog Discovery para verificar o funcionamento da comunicação serial com o microcontrolador.'),h(4,'Testes realizados'),p('Os testes com o Analog Discovery apresentaram resultado OK. A tabela segue a configuração e o protocolo do firmware.'),tests,h(5,'Análise técnica e pontos de atenção'),p('O tamanho reduzido do protótipo e as interferências entre as teclas motivaram sua ampliação e impediram seguir o Planejamento da Semana 2.'),h(6,'Conclusões'),p('Na Semana 2, o grupo remodelou o piano, programou a interface web e o firmware e testou a comunicação serial com o Analog Discovery, com resultados OK.')]
def page(c,d):c.setFont('Arial',12);c.drawRightString(A4[0]-57,A4[1]-48,str(d.page))
out='output/pdf/Semana2_T5B05_Relato_Modelo.pdf'
SimpleDocTemplate(out,pagesize=A4,leftMargin=56.7,rightMargin=56.7,topMargin=76,bottomMargin=48).build(story,onFirstPage=page,onLaterPages=page)
d=fitz.open(out);print(len(d))
for i,pg in enumerate(d):pg.get_pixmap(matrix=fitz.Matrix(1.2,1.2)).save(f'tmp/pdfs/modelo-final-{i+1}.png')
