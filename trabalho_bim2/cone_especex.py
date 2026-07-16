import os
import getpass
import numpy as np

# === GAMBIARRA DO BEM: Injetando o MiKTeX no PATH sem precisar de Admin ===
usuario = getpass.getuser()
caminhos_possiveis = [
    rf"C:\Users\{usuario}\AppData\Local\Programs\MiKTeX\miktex\bin\x64",
    r"C:\Program Files\MiKTeX\miktex\bin\x64",
    rf"C:\Users\{usuario}\AppData\Local\MiKTeX\miktex\bin\x64",
]

for caminho in caminhos_possiveis:
    if os.path.exists(caminho):
        os.environ["PATH"] += os.pathsep + caminho
        break
# =========================================================================

from manim import *

class ResolucaoEsPCEx(Scene):
    def construct(self):
        # Título focado na questão
        titulo = Text("Resolução: EsPCEx - Escoamento no Cone", font_size=26).to_edge(UP, buff=0.3)
        self.play(Write(titulo))
        self.wait(0.5)

        # =========================================================================
        # GEOMETRIA DO CONE - ÁGUA E ÓLEO (Lado Esquerdo)
        # =========================================================================
        desloc = LEFT * 3.2 + DOWN * 0.8
        
        raio_maior_x = 1.5
        raio_maior_y = 0.4
        
        # Metade da altura (t = 0.5)
        t = 0.5
        raio_menor_x = raio_maior_x * t
        raio_menor_y = raio_maior_y * t
        
        centro_B = np.array([0, 1.2, 0]) + desloc  # No topo (cone invertido do exercício)
        centro_b = np.array([0, -0.4, 0]) + desloc # Divisão água/óleo
        V = np.array([0, -2.0, 0]) + desloc       # Vértice apontando para baixo

        # Base superior (Óleo)
        base_superior = Ellipse(width=raio_maior_x*2, height=raio_maior_y*2, color=BLUE).shift(centro_B)
        fill_superior = Ellipse(width=raio_maior_x*2, height=raio_maior_y*2, fill_color=YELLOW, fill_opacity=0.4, stroke_width=0).shift(centro_B)

        # Interface Água/Óleo (metade da altura)
        interface = Ellipse(width=raio_menor_x*2, height=raio_menor_y*2, color=BLUE_D).shift(centro_b)
        fill_interface = Ellipse(width=raio_menor_x*2, height=raio_menor_y*2, fill_color=BLUE_E, fill_opacity=0.5, stroke_width=0).shift(centro_b)

        # Geratrizes do Cone Invertido
        pt_ext_esq_B = centro_B + LEFT * raio_maior_x
        pt_ext_dir_B = centro_B + RIGHT * raio_maior_x
        pt_ext_esq_b = centro_b + LEFT * raio_menor_x
        pt_ext_dir_b = centro_b + RIGHT * raio_menor_x

        geratriz_esq_oleo = Line(pt_ext_esq_B, pt_ext_esq_b)
        geratriz_dir_oleo = Line(pt_ext_dir_B, pt_ext_dir_b)
        geratriz_esq_agua = Line(pt_ext_esq_b, V)
        geratriz_dir_agua = Line(pt_ext_dir_b, V)

        # Linha de Altura Lateral para indicação de h e h/2
        linha_altura_total = Line(centro_B + LEFT*2.2, V + LEFT*2.2, color=GRAY_B)
        linha_altura_agua = Line(centro_b + LEFT*1.8, V + LEFT*1.8, color=BLUE_B)

        # Agrupando Geometria
        cone_inicial = VGroup(
            fill_superior, fill_interface,
            base_superior, interface,
            geratriz_esq_oleo, geratriz_dir_oleo,
            geratriz_esq_agua, geratriz_dir_agua,
            linha_altura_total, linha_altura_agua
        )

        # Rótulos textuais na figura
        txt_oleo = Text("Óleo", font_size=18, color=YELLOW).move_to(centro_b + UP*0.6)
        txt_agua = Text("Água", font_size=18, color=BLUE_A).move_to(V + UP*0.6)
        lbl_h = MathTex("h", font_size=22).next_to(linha_altura_total, LEFT, buff=0.1)
        lbl_h2 = MathTex("h/2", font_size=18, color=BLUE_B).next_to(linha_altura_agua, LEFT, buff=0.1)
        lbl_R = MathTex("R", font_size=20).next_to(centro_B, UR, buff=0.4)

        labels = VGroup(txt_oleo, txt_agua, lbl_h, lbl_h2, lbl_R)

        self.play(Create(cone_inicial), Write(labels), run_time=2)
        self.wait(1)

        # =========================================================================
        # PASSO A PASSO DA RESOLUÇÃO (Lado Direito)
        # =========================================================================
        pos_eq = RIGHT * 2.8

        # Passo 1: Razão de Semelhança da Água
        passo1_txt = Text("1. Volume da Água (ponta):", font_size=14, color=BLUE).move_to(pos_eq + UP*1.8)
        eq1 = MathTex(
            "\\frac{V_{\\text{água}}}{V_{\\text{total}}} = \\left( \\frac{h/2}{h} \\right)^3 = \\frac{1}{8}",
            font_size=22
        ).next_to(passo1_txt, DOWN, buff=0.2)

        self.play(Write(passo1_txt), Write(eq1))
        self.wait(2)

        # Passo 2: Razão do Óleo
        passo2_txt = Text("2. Volume do Óleo:", font_size=14, color=YELLOW).next_to(eq1, DOWN, buff=0.4)
        eq2 = MathTex(
            "V_{\\text{óleo}} = V_{\\text{total}} - V_{\\text{água}}",
            font_size=20
        ).next_to(passo2_txt, DOWN, buff=0.2)
        eq2_sub = MathTex(
            "V_{\\text{óleo}} = V_{\\text{total}} - \\frac{1}{8}V_{\\text{total}} = \\frac{7}{8}V_{\\text{total}}",
            font_size=20
        ).next_to(eq2, DOWN, buff=0.1)

        self.play(Write(passo2_txt))
        self.play(Write(eq2))
        self.play(FadeIn(eq2_sub, shift=UP))
        self.wait(2.5)

        # Limpar para a segunda parte da álgebra
        self.play(
            FadeOut(passo1_txt), FadeOut(eq1),
            FadeOut(passo2_txt), FadeOut(eq2), FadeOut(eq2_sub)
        )

        # Passo 3: Escoamento (Óleo assume a ponta)
        passo3_txt = Text("3. Após escoar a água:", font_size=14, color=ORANGE).move_to(pos_eq + UP*1.8)
        passo3_sub = Text("O óleo ocupa a ponta com altura H.", font_size=12, color=GRAY_B).next_to(passo3_txt, DOWN, buff=0.1)
        
        eq3 = MathTex(
            "\\frac{V_{\\text{óleo}}}{V_{\\text{total}}} = \\left( \\frac{H}{h} \\right)^3",
            font_size=22
        ).next_to(passo3_sub, DOWN, buff=0.3)

        self.play(Write(passo3_txt), Write(passo3_sub))
        self.play(Write(eq3))
        self.wait(2)

        # Passo 4: Igualando as frações
        eq4 = MathTex(
            "\\frac{7}{8} = \\frac{H^3}{h^3} \\implies H^3 = \\frac{7}{8}h^3",
            font_size=22
        ).next_to(eq3, DOWN, buff=0.3)
        
        self.play(Write(eq4))
        self.wait(2)

        # Limpar para o resultado final destacado
        self.play(FadeOut(passo3_txt), FadeOut(passo3_sub), FadeOut(eq3), FadeOut(eq4))

        # Resultado final idêntico à alternativa do PDF (Letra A)
        final_txt = Text("Resposta Final (Alternativa A):", font_size=15, color=GREEN).move_to(pos_eq + UP*1.0)
        
        # H = h / (8/7)^(1/3)
        eq_final = MathTex(
            "H = \\frac{h}{\\sqrt[3]{\\frac{8}{7}}} = \\frac{h\\sqrt[3]{7}}{2}",
            font_size=26, color=GREEN
        ).next_to(final_txt, DOWN, buff=0.3)

        box = SurroundingRectangle(eq_final, color=GREEN, buff=SMALL_BUFF)

        self.play(Write(final_txt), Write(eq_final))
        self.play(Create(box))
        self.wait(4)