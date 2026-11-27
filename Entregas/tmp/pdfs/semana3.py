from pathlib import Path
import pymupdf as fitz
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, black
from reportlab.lib.pagesizes import A4
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
root=Path('/Users/danshoji/SensoPianoV2/Entregas')
blue=HexColor('#092E87')
body=ParagraphStyle('body',fontName='Helvetica',fontSize=11,leading=14,alignment=TA_JUSTIFY,spaceAfter=8)
head=ParagraphStyle('head',parent=body,fontName='Helvetica-Bold',textColor=blue,spaceBefore=12,spaceAfter=8,keepWithNext=True)
cell=ParagraphStyle('cell',parent=body,fontSize=10,leading=12,alignment=0,spaceAfter=0)
center=ParagraphStyle('center',parent=body,alignment=TA_CENTER)
def p(s,style=body):return Paragraph(s,style)
def h(s):return p(s,head)
def table(rows,widths):
 t=Table([[p(str(c),cell) for c in row] for row in rows],colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.5,black),('BACKGROUND',(0,0),(-1,0),HexColor('#D0D0D0')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
 return t
story=[p('<b><font color="#092E87">SEMANA 3 - PROJETO E PLANEJAMENTO</font></b>',center),p('Projeto SensoPiano - Piano interativo para aprendizagem musical<br/>Planejamento da Bancada B5 - Turma 5 - Prof. Paulo Cugnasca<br/>Data de emissão: 9 de novembro de 2026',center),
h('9 OBJETIVO E ESCOPO DA AULA'),
p('Após a reimpressão da estrutura do piano, o grupo planeja remontar o protótipo nesta aula e verificar o funcionamento de todas as conexões, dos LEDs e dos switches. Esta seção acrescenta o planejamento da Semana 3 ao documento, dando continuidade às atividades anteriores.'),
p('A reimpressão já foi realizada. A remontagem e os testes descritos a seguir são atividades previstas: seus resultados serão registrados durante a aula. O objetivo é obter um piano remontado, com cada tecla e indicador verificados e com eventuais falhas identificadas.'),
h('10 MONTAGEM E FUNCIONAMENTO PREVISTO'),
p('Primeiro, conferir as peças reimpressas e o encaixe das 12 teclas, verificando se há atrito, interferências entre teclas ou dificuldade de retorno. Em seguida, reinstalar os switches e os LEDs, organizar os fios e reconectar o conjunto conforme o esquemático e a pinagem efetivamente utilizados.'),
p('Com a alimentação desligada, conferir continuidade, fixação dos contatos, polaridade dos LEDs, resistores, alimentação e GND comum. Verificar a ausência de curtos entre alimentação e terra antes de energizar. Qualquer ajuste de ligação deverá ser feito com o circuito desligado.'),
p('Após a conferência, usar uma rotina de diagnóstico para ler cada switch e comandar cada LED individualmente. Na verificação conjunta, pressionar cada tecla e observar sua entrada e a resposta visual correspondente, conferindo o mapeamento entre tecla, switch e LED.'),
h('11 ATIVIDADES PLANEJADAS'),
table([['<b>ID</b>','<b>Atividade</b>','<b>Evidência prevista</b>'],['A1','Conferir peças e remontar a estrutura, as teclas, os switches e os LEDs.','Fotos da montagem e verificação do movimento das 12 teclas.'],['A2','Reconectar e conferir todos os cabos e contatos conforme o esquemático.','Mapa de ligações conferido e registro de continuidade e alimentação.'],['A3','Testar separadamente todos os switches e todos os LEDs.','Resultado por tecla e por LED, com falhas identificadas.'],['A4','Testar o conjunto remontado, corrigir falhas e repetir os testes afetados.','Correspondência tecla/entrada/LED verificada e pendências registradas.']],[30,245,207]),
PageBreak(),h('12 PLANO DE TESTE E CRITÉRIOS DE ACEITAÇÃO'),
p('Executar os testes em todas as 12 teclas e em todos os LEDs e switches instalados, incluindo os controles adicionais, se presentes. Os campos de resultado permanecerão em branco até a execução.'),
table([['<b>ID</b>','<b>Cenário / procedimento</b>','<b>Resultado esperado</b>','<b>OK?</b>'],['T8','Acionar e soltar cada tecla após a remontagem.','Movimento e retorno livres, sem travamento ou interferência nas teclas vizinhas.',''],['T9','Com o circuito desligado, conferir fios, continuidade, polaridade e conexões; depois verificar a alimentação.','Ligações de acordo com o esquemático, contatos firmes e alimentação adequada aos componentes.',''],['T10','Ler cada switch: solto, pressionado e liberado; repetir 10 vezes por tecla.','Entrada correta em todas as repetições, sem falhas ou acionamento de outra entrada; após filtragem, um evento por pressão.',''],['T11','Acender e apagar cada LED individualmente e testar os estados previstos na rotina de diagnóstico.','Todos respondem ao comando correto, sem falhas, trocas de posição ou acionamentos indevidos.',''],['T12','Pressionar cada tecla e observar sua entrada e seu LED; testar teclas vizinhas em sequência.','Correspondência correta entre tecla, switch e LED, sem interferência mecânica ou elétrica entre canais.',''],['T13','Corrigir falhas encontradas e repetir os testes dos canais afetados e a sequência completa.','Correções verificadas; falhas não resolvidas registradas como pendências.','']],[36,190,218,38]),
h('13 ORGANIZAÇÃO E ENTREGÁVEIS'),
p('Distribuir entre os quatro integrantes as funções de remontagem mecânica, conferência elétrica, execução dos testes e registro dos resultados. Executar, nesta ordem: inspeção das peças, remontagem, conferência das ligações, testes individuais, teste integrado e revisão das pendências. Ajustar o tempo de cada etapa à duração disponível da aula.'),
p('Entregar fotos do piano remontado, identificação das conexões conferidas, tabela de testes preenchida e registro por tecla/LED/switch. Anotar as falhas, as correções e o resultado do novo teste. Considerar a verificação concluída somente após testar todos os canais previstos; registrar os demais como pendentes.'),
h('14 REGISTRO PARA PREENCHIMENTO'),
table([['<b>Verificação / integração</b>','<b>Resultado a preencher na aula</b>'],['Data, presentes e versão do código de teste',''],['Tecla / LED / switch; teste e resultado',''],['Falha, correção e resultado do novo teste',''],['Evidências, pendências e responsáveis','']],[230,252])]
def page(c,d):
 c.setFont('Helvetica',10);c.drawRightString(A4[0]-57,A4[1]-29,str(d.page+5))
appendix=root/'tmp/pdfs/acrescimo_semana3.pdf'
SimpleDocTemplate(str(appendix),pagesize=A4,leftMargin=56.7,rightMargin=56.7,topMargin=55,bottomMargin=45).build(story,onFirstPage=page,onLaterPages=page)
src=fitz.open(root/'Planejamento_Semana2.pdf'); addition=fitz.open(appendix)
assert len(addition)==2,len(addition)
src.insert_pdf(addition)
out=root/'output/pdf/Planejamento_Semana3.pdf'
src.save(out)
original=fitz.open(root/'Planejamento_Semana2.pdf')
for i in range(5):assert src[i].get_text()==original[i].get_text()
for i in range(5,len(src)):src[i].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(str(root/f'tmp/pdfs/semana3-pagina-{i+1}.png'))
print(out);print('7 páginas; 5 páginas originais preservadas; 2 páginas acrescentadas.')
