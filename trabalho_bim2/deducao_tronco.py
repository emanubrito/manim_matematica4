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

class DeducaoTronco(Scene):
    def construct(self):
        # Título principal (reduzido para caber no topo)
        titulo = Text("Dedução do Volume do Tronco de Pirâmide", font_size=28).to_edge(UP, buff=0.3)
        self.play(Write(titulo))
        self.wait(0.5)

        # =========================================================================
        # CONSTRUÇÃO DA GEOMETRIA (Lado Esquerdo)
        # =========================================================================
        # Pontos de referência para a Pirâmide Maior (Perspectiva 2D)
        # Deslocamos tudo ligeiramente para a esquerda (shift LEFT * 3)
        desloc = LEFT * 3.2 + DOWN * 0.8
        
        A = np.array([-1.5, -1.2, 0]) + desloc
        B = np.array([0.5, -1.2, 0]) + desloc
        C = np.array([1.2, -0.4, 0]) + desloc
        D = np.array([-0.8, -0.4, 0]) + desloc  # Vértice traseiro (invisível/pontilhado)
        V = np.array([0, 2.2, 0]) + desloc      # Ápice da pirâmide

        # Proporção do corte do tronco (60% de altura do ápice até a base)
        t = 0.55  
        A_p = A + t * (V - A)
        B_p = B + t * (V - B)
        C_p = C + t * (V - C)
        D_p = D + t * (V - D)

        # Centro das bases para desenhar as alturas internas
        centro_B = (A + B + C + D) / 4
        centro_b = (A_p + B_p + C_p + D_p) / 4

        # --- Criando as superfícies (polígonos com preenchimento suave) ---
        base_maior_fill = Polygon(A, B, C, D, stroke_width=0, fill_color=BLUE_E, fill_opacity=0.3)
        base_menor_fill = Polygon(A_p, B_p, C_p, D_p, stroke_width=0, fill_color=RED_E, fill_opacity=0.4)

        # --- Arestas Visíveis e Invisíveis (Pontilhadas) ---
        # Base Maior
        b_maior_visivel = VGroup(Line(A, B), Line(B, C))
        b_maior_invisivel = VGroup(DashedLine(C, D), DashedLine(D, A))
        
        # Base Menor (Plano de corte)
        b_menor_visivel = VGroup(Line(A_p, B_p), Line(B_p, C_p))
        b_menor_invisivel = VGroup(DashedLine(C_p, D_p), DashedLine(D_p, A_p))

        # Arestas Laterais do Tronco
        arestas_tronco_visiveis = VGroup(Line(A, A_p), Line(B, B_p), Line(C, C_p))
        aresta_tronco_invisivel = DashedLine(D, D_p)

        # Arestas Laterais da Pirâmide Menor (Topo)
        arestas_topo_visiveis = VGroup(Line(A_p, V, color=GRAY), Line(B_p, V, color=GRAY), Line(C_p, V, color=GRAY))
        aresta_topo_invisivel = DashedLine(D_p, V, color=GRAY)

        # Linhas de Altura Interna
        linha_k = Line(centro_B, centro_b, color=YELLOW)      # Altura do Tronco
        linha_d = Line(centro_b, V, color=ORANGE)             # Altura da pirâmide menor
        
        # Agrupamento das figuras
        piramide_maior = VGroup(
            base_maior_fill, base_menor_fill,
            b_maior_visivel, b_maior_invisivel,
            b_menor_visivel, b_menor_invisivel,
            arestas_tronco_visiveis, aresta_tronco_invisivel,
            arestas_topo_visiveis, aresta_topo_invisivel,
            linha_k, linha_d
        )

        # --- Rótulos (Labels) da figura ---
        lbl_SB = MathTex("S_B", color=BLUE_B, font_size=24).next_to(B, DOWN, buff=0.1)
        lbl_Sb = MathTex("S_b", color=RED_B, font_size=24).next_to(B_p, UR, buff=-0.1)
        lbl_k = MathTex("k", color=YELLOW, font_size=24).next_to(linha_k.get_center(), RIGHT, buff=0.1)
        lbl_d = MathTex("d", color=ORANGE, font_size=24).next_to(linha_d.get_center(), RIGHT, buff=0.1)

        labels_figura = VGroup(lbl_SB, lbl_Sb, lbl_k, lbl_d)

        # Desenhar a figura no lado esquerdo
        self.play(Create(piramide_maior), Write(labels_figura), run_time=2.5)
        self.wait(1)

        # =========================================================================
        # EQUAÇÕES (Lado Direito)
        # =========================================================================
        # Posicionamento das equações deslocado para a direita (RIGHT * 2.5)
        pos_eq = RIGHT * 2.8

        # Passo 1: Subtração de Volumes
        eq1 = MathTex(
            "V_{\\text{tronco}} = V_{\\text{maior}} - V_{\\text{menor}}", 
            font_size=24
        ).move_to(pos_eq + UP * 1.8)
        
        eq1_sub = MathTex(
            "V_{\\text{tronco}} = \\frac{1}{3} S_B h - \\frac{1}{3} S_b d", 
            font_size=24
        ).next_to(eq1, DOWN, buff=0.3)

        self.play(Write(eq1))
        self.play(FadeIn(eq1_sub, shift=UP))
        self.wait(2)

        # Passo 2: Semelhança
        semelhanca_texto = Text("Pela semelhança de pirâmides:", font_size=16, color=BLUE).next_to(eq1_sub, DOWN, buff=0.4)
        eq_semelhanca = MathTex(
            "\\frac{S_b}{S_B} = \\left(\\frac{d}{h}\\right)^2 \\implies d\\sqrt{S_B} = h\\sqrt{S_b}", 
            font_size=22
        ).next_to(semelhanca_texto, DOWN, buff=0.3)

        self.play(Write(semelhanca_texto), Write(eq_semelhanca))
        self.wait(2.5)

        # Limpar área das equações para o próximo bloco
        self.play(
            FadeOut(eq1), FadeOut(eq1_sub), 
            FadeOut(semelhanca_texto), FadeOut(eq_semelhanca)
        )

        # Passo 3: Alturas em função de k
        eq_k = MathTex("h = d + k", font_size=26, color=YELLOW).move_to(pos_eq + UP * 1.8)
        eq_d_h = MathTex(
            "d = \\frac{k\\sqrt{S_b}}{\\sqrt{S_B} - \\sqrt{S_b}} \\quad \\text{e} \\quad h = \\frac{k\\sqrt{S_B}}{\\sqrt{S_B} - \\sqrt{S_b}}", 
            font_size=20
        ).next_to(eq_k, DOWN, buff=0.4)

        self.play(Write(eq_k))
        self.play(Write(eq_d_h))
        self.wait(2.5)

        # Passo 4: Substituição Algébrica
        eq_algebra = MathTex(
            "V_{\\text{tronco}} = \\frac{k}{3} \\left[ \\frac{(\\sqrt{S_B})^3 - (\\sqrt{S_b})^3}{\\sqrt{S_B} - \\sqrt{S_b}} \\right]",
            font_size=20
        ).next_to(eq_d_h, DOWN, buff=0.4)
        
        self.play(Write(eq_algebra))
        self.wait(2.5)

        # Limpando equações intermediárias para o fechamento
        self.play(FadeOut(eq_k), FadeOut(eq_d_h), FadeOut(eq_algebra))

        prod_notavel = MathTex(
            "x^3 - y^3 = (x-y)(x^2 + xy + y^2)",
            font_size=22, color=YELLOW
        ).move_to(pos_eq + UP * 1.2)
        
        self.play(Write(prod_notavel))
        self.wait(1.5)

        # Fórmula final destacada no lado direito
        formula_final = MathTex(
            "V_{\\text{tronco}} = \\frac{k}{3} \\left( S_B + \\sqrt{S_B S_b} + S_b \\right)",
            font_size=24, color=GREEN
        ).next_to(prod_notavel, DOWN, buff=0.6)
        
        box = SurroundingRectangle(formula_final, color=GREEN, buff=SMALL_BUFF)

        self.play(Write(formula_final))
        self.play(Create(box))
        self.wait(4)