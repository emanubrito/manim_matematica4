## Abra o arquivo .gitignore
Adicione:

    # Ignorar o ambiente virtual
    venv/
    .venv/

    # Ignorar a pasta do FFmpeg que você baixou
    ffmpeg-8.1.2-essentials_build/

    # Ignorar mídias geradas pelo Manim
    media/

## No terminal:

cd trabalho_bim2

.\venv\Scripts\activate.bat

pip install manim

# Executar deducao_tronco.py:

manim -pql deducao_tronco.py DeducaoTronco

# Executar cone_especex.py:

manim -pql cone_especex.py ResolucaoEsPCEx