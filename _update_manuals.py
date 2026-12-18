import base64, os, shutil, re, pathlib

base = pathlib.Path('.')
b64 = open(base/'app/static/logo_small_b64.txt').read().strip()
logo_block = f'''<p align="center"><img src="data:image/png;base64,{b64}" alt="SkillFast" width="220"></p>

'''

# Map: course slug -> source manual filename (in skillfast_plataforma/app/materials)
# Use the best/most complete manual for each course.
mapping = {
    "empreendedorismo-pratico": "livro_1_empreendedorismo_pratico.md",
    "gestao-emocional-e-resiliencia": "livro_2_gestao_emocional_resiliencia.md",
    "atendimento-ao-cliente": "atendimento_ao_cliente_manual_completo.md",
    "bartender": "manual_completo_barman.md",
    "confeitaria-bolos-e-doces": "confeitaria_pr_tica_manual_completo.md",
    "gestao-de-estoque": "manual_completo_gest_o_de_estoque.md",
    "maquiagem-profissional-pratica": "manual_maquiagem_profissional_na_pr_tica_skillfast.md",
    "manutencao-de-motos": "manual_mec_nica_de_motos_skillfast.md",
    "marketing-digital-basico": "marketing_digital_manual_completo.md",
    "operador-de-caixa": "manual_completo_operador_de_caixa.md",
    "pacote-office-produtividade": "manual_pacote_office_skillfast.md",
}

src_dir = base/'skillfast_plataforma/app/materials'
out_dir = base/'app/materials'
out_dir.mkdir(parents=True, exist_ok=True)

# Clean, normalized destination names per slug
dest_names = {
    "empreendedorismo-pratico": "empreendedorismo_pratico_manual.md",
    "gestao-emocional-e-resiliencia": "gestao_emocional_resiliencia_manual.md",
    "atendimento-ao-cliente": "atendimento_ao_cliente_manual.md",
    "bartender": "bartender_manual.md",
    "confeitaria-bolos-e-doces": "confeitaria_bolos_e_doces_manual.md",
    "gestao-de-estoque": "gestao_de_estoque_manual.md",
    "maquiagem-profissional-pratica": "maquiagem_profissional_manual.md",
    "manutencao-de-motos": "manutencao_de_motos_manual.md",
    "marketing-digital-basico": "marketing_digital_manual.md",
    "operador-de-caixa": "operador_de_caixa_manual.md",
    "pacote-office-produtividade": "pacote_office_manual.md",
}

def clean_text(text):
    # normalize common mojibake/missing chars patterns lightly and fix title lines
    # replace the broken replacement chars
    text = text.replace('\ufffd', '')
    # normalize Windows line endings
    text = text.replace('\r\n', '\n')
    return text

def ensure_logo(text):
    # remove existing leading logo/data-image blocks or old logo lines to avoid duplicates
    # if already has our base64 marker, skip
    if 'data:image/png;base64,' in text[:2000]:
        # replace existing top logo block
        # remove first <p align="center"><img ...></p> block
        text2 = re.sub(r'^\s*<p[^>]*align="center"[^>]*>\s*<img[^>]*data:image/png;base64[^>]*>\s*</p>\s*', '', text, count=1, flags=re.S|re.I)
        if text2 == text:
            # maybe markdown image
            text2 = re.sub(r'^\s*!\[.*?\]\(data:image/png;base64[^)]*\)\s*', '', text, count=1, flags=re.S)
        text = text2
    # Also remove a leading standalone logo reference line like ![SkillFast](logo.png)
    text = re.sub(r'^\s*!\[SkillFast[^\]]*\]\([^)]+\)\s*\n', '', text, count=1)
    return logo_block + text.lstrip('\n')

for slug, src_name in mapping.items():
    src = src_dir/src_name
    if not src.exists():
        print('MISSING', slug, src)
        continue
    text = src.read_text(encoding='utf-8', errors='ignore')
    text = clean_text(text)
    text = ensure_logo(text)
    dest = out_dir/dest_names[slug]
    dest.write_text(text, encoding='utf-8')
    print('ok', slug, '->', dest.name, len(text))

# Also keep the old names as copies? no, keep clean.
# Remove the old bad-named duplicates we created earlier if they conflict? keep only new ones.
print('done')
