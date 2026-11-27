from pathlib import Path
import pymupdf as f
root=Path('/Users/danshoji/SensoPianoV2/Entregas')
path=root/'output/pdf/Planejamento_Semana5.pdf'
p=f.open(path);count=0;changed=[]
for i in range(9):
 page=p[i];altered=False
 for t in page.find_tables().tables:
  rows=t.extract();head=rows[0]
  if head[-1]=='OK?':
   for row in t.rows[1:]:
    r=f.Rect(row.cells[-1]);page.insert_textbox(f.Rect(r.x0+2,r.y0+8,r.x1-2,r.y1-2),'OK',fontname='helv',fontsize=9,align=1);count+=1;altered=True
  elif len(head)==3 and head[1]=='Atividade':
   for row in t.rows[1:]:
    r=f.Rect(row.cells[0]);page.insert_textbox(f.Rect(r.x0+2,r.y0+23,r.x1-2,r.y1-1),'OK',fontname='helv',fontsize=8,align=1);count+=1;altered=True
 if altered:changed.append(i)
p.saveIncr();p.close()
check=f.open(path)
for i in changed:check[i].get_pixmap(matrix=f.Matrix(1.1,1.1)).save(str(root/f'tmp/pdfs/ok-pagina-{i+1}.png'))
assert all('OK' not in check[i].get_text().replace('OK?','') for i in [9,10])
print(count,'itens marcados; Semana 5 em aberto. Páginas:',changed)
