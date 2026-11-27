from pathlib import Path
exec(Path('Entregas/tmp/pdfs/semana3.py').read_text().split('story=')[0])
story=[p('<b><font color="#092E87">SEMANA 4 - PROJETO E PLANEJAMENTO</font></b>',center),p('Projeto SensoPiano - Piano interativo para aprendizagem musical<br/>Planejamento da Bancada B5 - Turma 5 - Prof. Paulo Cugnasca<br/>Data de emissão: 16 de novembro de 2026',center),
h('15 OBJETIVO E ESCOPO DA AULA'),
p('Após a reimpressão 3D, a desmontagem do piano antigo e os testes das novas conexões realizados na Semana 3, a Semana 4 terá como foco testar o funcionamento do modo Aprendizado. A remontagem e a conferência básica das conexões serão etapas de preparação para executar a atividade no piano.'),
p('A meta será verificar o início da sessão, a indicação da nota esperada, o reconhecimento de respostas corretas e incorretas, o avanço da sequência e a conclusão da atividade. Os resultados serão registrados durante a aula, incluindo falhas e correções necessárias.'),
h('16 FUNCIONAMENTO PREVISTO DO MODO APRENDIZADO'),
p('Selecionar o modo Aprender e acionar o início da atividade. Conferir se os contadores são zerados e se a indicação visual corresponde à primeira nota esperada. Utilizar a sequência documentada no projeto: C3, D4, E5, C#6, E5 e F6, confirmando-a na versão programada na placa.'),
p('Uma tecla correta deve incrementar os acertos e avançar para a próxima nota. Uma tecla incorreta deve incrementar os erros e manter a nota esperada. Cada tentativa exige uma única tecla válida, após a liberação de todas as teclas; manter uma tecla pressionada ou tocar um acorde não deve gerar novas tentativas.'),
p('Ao completar as seis notas, verificar a indicação de conclusão. Conferir as métricas disponíveis: tentativas = acertos + erros; progresso = acertos / 6; acurácia = 100 × acertos / tentativas. Sem tentativas, a acurácia deve ser apresentada como indisponível. Para uma nova sessão, retornar ao modo Livre, selecionar Aprender e acionar o início.'),
h('17 ATIVIDADES PLANEJADAS'),
table([['<b>ID</b>','<b>Atividade</b>','<b>Evidência prevista</b>'],['A5','Preparar o piano remontado e conferir entradas, LEDs e versão do código.','Montagem pronta e versão utilizada registrada.'],['A6','Executar uma sessão do modo Aprendizado com respostas corretas.','Sequência de notas, indicações visuais e conclusão registradas.'],['A7','Testar nota errada, tecla mantida e duas teclas simultâneas.','Comparação entre comportamento esperado e observado.'],['A8','Conferir contadores, reinício da sessão e repetir cenários após correções.','Resultados, métricas disponíveis e pendências documentados.']],[36,239,207]),
h('18 RISCOS E AÇÕES PREVISTAS'),
p('<b>Indicação ou sequência incorreta:</b> comparar LEDs e notas com a sequência programada. <b>Avanço indevido ou contagem duplicada:</b> testar erros, liberação de teclas e filtragem dos switches. <b>Falhas físicas:</b> revisar os canais afetados antes de repetir o ensaio. <b>Métricas indisponíveis:</b> registrar a limitação e validar separadamente o comportamento observável do modo.'),
PageBreak(),h('19 PLANO DE TESTE E CRITÉRIOS DE ACEITAÇÃO'),
p('Executar os cenários na placa com uma sequência conhecida. Os campos de resultado deverão ser preenchidos durante a aula; a aprovação em simulação não substitui a verificação física.'),
table([['<b>ID</b>','<b>Cenário / procedimento</b>','<b>Resultado esperado</b>','<b>OK?</b>'],['T14','Selecionar Aprender e iniciar uma nova atividade.','Contadores zerados; primeira nota indicada corretamente; atividade pronta para receber uma resposta.',''],['T15','Tocar corretamente as seis notas, liberando as teclas entre respostas.','Um acerto por resposta; avanço na ordem prevista; seis acertos e conclusão ao final.',''],['T16','Em nova sessão, tocar uma nota errada e depois a correta.','Erro incrementa uma vez e mantém a nota esperada; a resposta correta seguinte incrementa acertos e avança.',''],['T17','Manter uma tecla pressionada, testar tecla já pressionada antes do início e tocar duas teclas juntas.','Sem novas tentativas por retenção, tecla anterior ao início ou acorde; liberar todas as teclas para rearmar a entrada.',''],['T18','Concluir uma sessão com um erro e seis acertos; conferir as métricas disponíveis.','7 tentativas, 6 acertos, 1 erro, progresso de 100% e acurácia de aproximadamente 85,7%; conclusão sinalizada.',''],['T19','Retornar a Livre, selecionar Aprender e iniciar outra sessão; repetir após correções.','Nova sessão começa na primeira nota, com contadores zerados e sem herdar o resultado anterior.','']],[36,190,218,38]),
h('20 ORGANIZAÇÃO E ENTREGÁVEIS'),
p('Distribuir entre os quatro integrantes a preparação física, a conferência do código e da sequência, a execução dos cenários e o registro dos resultados. Ajustar os tempos à duração disponível, priorizando uma sessão completa e os testes de erro e avanço.'),
p('Entregar a versão do código utilizada, a tabela preenchida, fotos ou vídeo da atividade e registros das métricas quando disponíveis. Anotar falhas, correções e novos testes. A meta de demonstração é executar o modo Aprendizado do início à conclusão, com respostas corretas e incorretas verificadas.'),
h('21 REGISTRO PARA PREENCHIMENTO'),
table([['<b>Item</b>','<b>Registro da aula</b>'],['Data, presentes, versão e sequência usada',''],['Cenário / resultado / evidência',''],['Acertos / erros / tentativas / conclusão',''],['Falhas, correções e pendências','']],[230,252])]
srcpath=root/'output/pdf/Planejamento_Semana3.pdf'
original=fitz.open(srcpath);n=len(original)
def page(c,d):
 c.setFont('Helvetica',10);c.drawRightString(A4[0]-57,A4[1]-29,str(n+d.page))
appendix=root/'tmp/pdfs/acrescimo_semana4.pdf'
SimpleDocTemplate(str(appendix),pagesize=A4,leftMargin=56.7,rightMargin=56.7,topMargin=55,bottomMargin=45).build(story,onFirstPage=page,onLaterPages=page)
addition=fitz.open(appendix);assert len(addition)==2,len(addition)
result=fitz.open(srcpath);result.insert_pdf(addition)
out=root/'output/pdf/Planejamento_Semana4.pdf';result.save(out)
check=fitz.open(out)
for i in range(n):assert original[i].get_pixmap().samples==check[i].get_pixmap().samples
for i in range(n,len(check)):check[i].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(str(root/f'tmp/pdfs/semana4-pagina-{i+1}.png'))
print(f'{n} páginas preservadas; {len(addition)} páginas acrescentadas. {out}')
