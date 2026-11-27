from pathlib import Path
exec(Path('Entregas/tmp/pdfs/semana3.py').read_text().split('story=')[0])
story=[p('<b><font color="#092E87">SEMANA 5 - PROJETO E PLANEJAMENTO</font></b>',center),p('Projeto SensoPiano - Piano interativo para aprendizagem musical<br/>Planejamento da Bancada B5 - Turma 5 - Prof. Paulo Cugnasca<br/>Data de emissão: 23 de novembro de 2026',center),
h('22 OBJETIVO E ESCOPO DA AULA'),
p('A Semana 5 será dedicada ao aperfeiçoamento do som do SensoPiano, à experimentação de novos timbres de instrumentos e à melhoria da sincronização dos LEDs. O objetivo é tornar a resposta sonora mais consistente e alinhar as indicações visuais às notas e aos estados da atividade.'),
p('A implementação de novos instrumentos será tratada como uma tentativa de ampliação do sistema. A meta é experimentar pelo menos um timbre adicional, avaliar sua viabilidade e registrar o resultado. A versão sonora atual deverá ser preservada como referência para comparação.'),
h('23 DESENVOLVIMENTO PREVISTO'),
p('<b>Aperfeiçoamento do som:</b> executar uma sequência conhecida e observar ruídos, distorções, cortes e diferenças de volume. Ajustar a geração e a reprodução do áudio, comparando as mesmas notas antes e depois das alterações, com volume de reprodução equivalente.'),
p('<b>Novos instrumentos:</b> selecionar um timbre candidato conforme os recursos disponíveis e experimentar sua implementação. Comparar sua identidade sonora com o timbre atual, mantendo a correspondência entre tecla e nota. Registrar limitações de memória, processamento ou reprodução encontradas.'),
p('<b>Sincronização dos LEDs:</b> conferir a implementação disponível e ajustar o acionamento dos indicadores aos eventos de nota e às mudanças de estado. No modo Livre, verificar a resposta visual associada à tecla. No modo Aprendizado, o LED deve indicar a nota esperada e acompanhar o avanço da sequência; uma resposta errada deve manter a indicação da nota a ser tocada.'),
h('24 ATIVIDADES PLANEJADAS'),
table([['<b>ID</b>','<b>Atividade</b>','<b>Evidência prevista</b>'],['A9','Registrar o som e o comportamento dos LEDs na versão inicial da aula.','Versão de referência e sequência de teste identificadas.'],['A10','Ajustar o áudio e experimentar pelo menos um novo timbre de instrumento.','Comparação sonora e registro da viabilidade do timbre.'],['A11','Revisar os eventos que comandam os LEDs e ajustar sua sincronização.','Registro do acionamento visual e de sua relação com notas e estados.'],['A12','Testar áudio e LEDs em conjunto e repetir cenários após correções.','Tabela de testes, gravações e pendências documentadas.']],[36,239,207]),
h('25 RISCOS E AÇÕES PREVISTAS'),
p('<b>Ruídos ou distorção:</b> comparar versões e ajustar níveis de áudio. <b>Timbre inviável:</b> avaliar recursos e manter o timbre atual funcional. <b>Atrasos ou LEDs incorretos:</b> revisar a ordem dos eventos e medir os intervalos quando possível. <b>Regressões:</b> repetir a sequência de referência após cada alteração relevante.'),
PageBreak(),h('26 PLANO DE TESTE E CRITÉRIOS DE ACEITAÇÃO'),
p('Os critérios abaixo são metas para a aula. Registrar o resultado observado, o timbre, a versão e as condições de cada teste. Separar a avaliação auditiva das medições de tempo efetivamente realizadas.'),
table([['<b>ID</b>','<b>Cenário / procedimento</b>','<b>Resultado esperado</b>','<b>OK?</b>'],['T20','Reproduzir a mesma sequência antes e depois dos ajustes, com volume equivalente.','Notas corretas e som consistente; redução dos problemas identificados, sem novos ruídos ou cortes perceptíveis.',''],['T21','Experimentar um novo timbre nas mesmas notas usadas na referência.','Timbre distinguível do atual e notas preservadas. Se inviável, documentar a limitação e manter a versão funcional.',''],['T22','No modo Livre, acionar e soltar cada tecla; repetir uma sequência rápida.','LED correspondente acompanha o evento previsto, sem trocas de canal, indicações presas ou perda de eventos.',''],['T23','No modo Aprendizado, executar respostas corretas e uma resposta errada.','LED indica a nota esperada; acerto avança a indicação; erro mantém a nota esperada, sem avanço visual indevido.',''],['T24','Repetir 10 acionamentos de uma tecla e comparar o início do som e a mudança do LED associado ao mesmo evento.','Registrar diferença temporal e variação antes e depois, quando mensuráveis; buscar reduzir atraso e inconsistência sem perder eventos.',''],['T25','Concluir e reiniciar uma atividade, repetindo com o novo timbre se disponível.','Som e LEDs coerentes com os estados da atividade; sem som ou indicação residual indevida entre sessões.','']],[36,190,218,38]),
h('27 ORGANIZAÇÃO E ENTREGÁVEIS'),
p('Distribuir entre os quatro integrantes os ajustes de áudio, a experimentação de timbres, a sincronização dos LEDs e o registro dos testes. Iniciar pela referência, testar cada alteração isoladamente e finalizar com o ensaio integrado. Ajustar os tempos à duração da aula.'),
p('Entregar o código utilizado, gravações comparativas, tabela preenchida e registro do novo timbre ou de sua limitação. Para sincronização, usar captura de sinais ou gravação adequada quando disponível, anotando o método e sua resolução. Se a avaliação for apenas perceptiva, registrá-la como qualitativa, sem atribuir valores em milissegundos.'),
h('28 REGISTRO PARA PREENCHIMENTO'),
table([['<b>Item</b>','<b>Registro da aula</b>'],['Versão inicial / final e timbres testados',''],['Qualidade sonora antes / depois',''],['Sincronização: método e resultado',''],['Falhas, correções e pendências','']],[230,252])]
srcpath=root/'output/pdf/Planejamento_Semana4.pdf'
original=fitz.open(srcpath);n=len(original)
def page(c,d):
 c.setFont('Helvetica',10);c.drawRightString(A4[0]-57,A4[1]-29,str(n+d.page))
appendix=root/'tmp/pdfs/acrescimo_semana5.pdf'
SimpleDocTemplate(str(appendix),pagesize=A4,leftMargin=56.7,rightMargin=56.7,topMargin=55,bottomMargin=45).build(story,onFirstPage=page,onLaterPages=page)
addition=fitz.open(appendix);assert len(addition)==2,len(addition)
result=fitz.open(srcpath);result.insert_pdf(addition)
out=root/'output/pdf/Planejamento_Semana5.pdf';result.save(out)
check=fitz.open(out)
for i in range(n):assert original[i].get_pixmap().samples==check[i].get_pixmap().samples
for i in range(n,len(check)):check[i].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(str(root/f'tmp/pdfs/semana5-pagina-{i+1}.png'))
print(f'{n} páginas preservadas; {len(addition)} páginas acrescentadas. {out}')
