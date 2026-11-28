from pathlib import Path
import json,re
p=Path(__file__).resolve().parent
books=json.loads((p/'books.json').read_text())
for b in books:
    if b['status']=='available':
        assert [x['n'] for x in b['pages']]==list(range(1,33)),b['id']
f=p/'index.html'; s=f.read_text(); data=json.dumps(books,ensure_ascii=False).replace('</','<\\/')
s=re.sub(r'(<script id="book-data" type="application/json">).*?(</script>)',lambda m:m[1]+data+m[2],s,flags=re.S); f.write_text(s)
