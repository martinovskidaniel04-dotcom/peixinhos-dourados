"""Copia o presente já publicado, confere arquivo por arquivo e prepara a pasta para o GitHub Pages."""
import hashlib, pathlib, re, time, urllib.request
ORIGEM = 'https://peixinhos-dourados.netlify.app/'
DESTINO = 'https://martinovskidaniel04-dotcom.github.io/peixinhos-dourados/'
TOTAL = '1bf792fea6f6341077ebb6ff4b09358b3a7db2a52fe9a4c5607ea166c916d2b1'
filmes = 'caixa1 caixa2 caixa3 caixa4 carta crescer final peixe subir vivo'.split()
webp = 'aberto1 aberto2 aberto3 aberto4 aberto5 acai apagado ceu envelope globo lacre lanche minipeixe mundo papel1 papel2 papel4 papelcarta peixe peixinho semente sub tras vale vidro'.split()
sons = 'bolha caixa carta crescer foto lacre rasgo subir'.split()
arquivos = ['index.html', 'estilo.css', 'site.js', 'peixes.js', 'gsap.min.js', 'd/sal.json', 'd/t.bin', 'n3/capa.jpg', 'n3/icone.png', 'n3/musica.mp3']
arquivos += [f'fonts/{n}.woff2' for n in ('br', 'ro', 'roi', 'sw')] + [f'n3/{n}.webp' for n in webp] + [f'n3/s_{n}.mp3' for n in sons]
arquivos += [f'n3/{n}.mp4' for n in filmes] + [f'n3/leve/{n}.mp4' for n in filmes]
arquivos += [f'd/f{i}.bin' for i in range(20)] + [f'd/m{i}.bin' for i in (0, 3, 6, 8, 10, 11, 13, 15, 16, 18)]
assert len(arquivos) == 97, len(arquivos)

def baixa(nome):
    for tentativa in range(4):
        try:
            with urllib.request.urlopen(ORIGEM + ('' if nome == 'index.html' else nome), timeout=60) as r:
                return r.read()
        except Exception as erro:
            print(nome, erro); time.sleep(3)
    raise SystemExit('não consegui baixar ' + nome)

raiz = pathlib.Path('site'); linhas = []
for nome in sorted(arquivos):
    dados = baixa(nome)
    if nome == 'index.html':  # tira só o que a outra hospedagem acrescenta na hora de servir
        t = dados.decode()
        t = re.sub(r'<!-- This site is hosted on Netlify.*?-->\n?', '', t, flags=re.S)
        t = re.sub(r'<script[^>]*/\.netlify/scripts/hud[^>]*></script>\n?', '', t)
        dados = t.encode()
    linhas.append(f'{hashlib.sha256(dados).hexdigest()}  {nome}\n')
    if nome == 'index.html':
        dados = dados.replace(ORIGEM.encode(), DESTINO.encode())
    (raiz / nome).parent.mkdir(parents=True, exist_ok=True); (raiz / nome).write_bytes(dados)
soma = hashlib.sha256(''.join(linhas).encode()).hexdigest()
print(len(linhas), 'arquivos,', sum(p.stat().st_size for p in raiz.rglob('*') if p.is_file()) // 1024, 'KB', soma)
if soma != TOTAL:
    print(''.join(linhas)); raise SystemExit('os arquivos não batem com o original')
